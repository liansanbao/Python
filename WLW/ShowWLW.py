import configparser
import datetime
import multiprocessing
import os
import sys

from PyQt6.QtCore import Qt, QThread, QTimer
from PyQt6.QtWidgets import *  # 从 PyQt6 中导入所需的类
from PyQt6.QtGui import *

from WLW.StockBase import WaringStockServer
from WLW.Tools.AppPaths import configPath, resolvePath
from WLW.Tools.CleanupEx import cleanupGeneratedFiles
from WLW.Tools.LoggingEx import logger
from WLW.Tools.ResponsiveLayout import make_responsive
from WLW.Tools.UiTheme import apply_theme, prepare_application
from WLW.Ui_WLW import Ui_WLW
from WLW.action import StockInfoAction, WaringStockAction, IncreaseFiveAction, PlateFundAction, MenuAction, \
    NoticesAction, AiStockAction
from WLW.model import DataOpreationModel, ChinaHolidaysModel

# 获取当前脚本的绝对路径
script_path = os.path.abspath(__file__)

# 获取所在文件夹路径
dir_path = str(os.path.dirname(script_path))

# 获取上一级目录
parent_dir = os.path.dirname(dir_path)

parent_dir = parent_dir.replace('\\', '/')

# 主窗口运行期间保持引用，避免在线模式下对象被回收导致后台同步线程被销毁
_active_lwlw = None


class UIWLW(QMainWindow):
    def __init__(self, parent = None):
        super().__init__(parent)

class DataSyncWorker(QThread):
    """启动时的节假日/风险个股同步，放到后台避免主界面卡住"""

    def __init__(self, lwlw, parent = None):
        super().__init__(parent)
        self.lwlw = lwlw

    def run(self):
        try:
            # 清理 30 天前的图表临时文件（HTML/PNG），PDF 保留
            cleanupGeneratedFiles(os.path.join(dir_path, 'action'))
            self.lwlw.china_holidays()
            self.lwlw.stock_info_question()
        except Exception as ex:
            logger.error(f'启动数据同步失败：{ex}')

class LWLW():
    def __init__(self, passKey, config, isOnline):
        self.__mainWindow = None
        self.__mainform = None
        # 读取配置文件
        self.config = config
        # self.config.read('_internal/config/config.ini', 'utf-8')  # 确保config.ini文件存在
        # 获取系统标题
        self.window_title = self.config.get('系统标题', 'window_title', fallback='A股主流资金')
        # 获取系统标题
        self.myself = self.config.get('投资', 'myself', fallback='')
        # 登录用户
        self.passKey = passKey
        # exe文件夹
        self.parentPath = parent_dir
        # 是否在线版
        self.isOnline = isOnline
        # 后台同步线程（窗口显示后启动，见 run()）
        self.sync_worker = None

    # 启动后台数据同步
    def startDataSync(self):
        if self.sync_worker is not None and self.sync_worker.isRunning():
            return
        self.sync_worker = DataSyncWorker(self)
        self.sync_worker.finished.connect(self.sync_worker.deleteLater)
        app = QApplication.instance()
        if app is not None:
            app.aboutToQuit.connect(self.waitDataSync)
        self.sync_worker.start()

    # 退出前等待同步线程结束，避免 QThread 运行中被销毁
    def waitDataSync(self):
        if self.sync_worker is not None and self.sync_worker.isRunning():
            self.sync_worker.wait(5000)

    # 风险个股数据同步
    def stock_info_question(self):
        opreationType = 'STOCK_INFO_QUESTION'
        yearMonth = datetime.datetime.today().strftime('%Y%m')
        # 交易日期
        yearMonthDom = str(DataOpreationModel.getDataInterval(opreationType))
        if yearMonthDom == yearMonth:
            return

        # 风险个股数据采集
        data_list = WaringStockServer.exec(self.config.get('ACCESS_SERVER', 'data_url'))
        if data_list and len(data_list) > 0:
            WaringStockServer.insertServere(data_list)
            ymd = datetime.datetime.today().strftime('%Y-%m-%d')
            ymdhms = datetime.datetime.today().strftime('%Y-%m-%d %H:%M:%S')
            DataOpreationModel.insert('', [(ymd, yearMonth, opreationType, ymdhms, ymdhms)])

    # 中国法定节假日数据同步
    def china_holidays(self):
        opreationType = 'China_Holidays'
        year = int(datetime.datetime.today().strftime('%Y'))
        # 交易日期
        opreationChinaCount = DataOpreationModel.getDataInterval(opreationType)
        if opreationChinaCount == year:
            return

        # 中国节假日数据采集
        data_list = ChinaHolidaysModel.exec(self.config.get('ACCESS_SERVER', 'data_url'), year)
        if data_list:
            ChinaHolidaysModel.insert(year, data_list)
            ymd = datetime.datetime.today().strftime('%Y-%m-%d')
            ymdhms = datetime.datetime.today().strftime('%Y-%m-%d %H:%M:%S')
            DataOpreationModel.insert('', [(ymd, year, opreationType, ymdhms, ymdhms)])

    def __init_mainWindow(self):
        self.__mainWindow = UIWLW()
        self.__mainform = Ui_WLW()
        self.__mainform.setupUi(self.__mainWindow)
        # 公开主窗口，供检索遮罩定位
        self.mainWindow = self.__mainWindow
        # 把绝对坐标界面转换为自适应布局
        make_responsive(self.__mainWindow)

    # 画面设定
    def settingContent(self):
        # 窗体标题
        icon = QIcon()
        icon.addPixmap(QPixmap(resolvePath('_internal/image/wlw.svg')), QIcon.Mode.Normal, QIcon.State.Off)
        self.__mainWindow.setWindowIcon(icon)
        self.__mainWindow.setWindowTitle(self.window_title)
        # 允许自由缩放/最大化，以自适应布局保证控件不变形
        self.__mainWindow.setWindowFlags(Qt.WindowType.Window
                                         | Qt.WindowType.WindowMinimizeButtonHint
                                         | Qt.WindowType.WindowMaximizeButtonHint
                                         | Qt.WindowType.WindowCloseButtonHint)
        self.__mainWindow.setMinimumSize(1280, 720)
        screen = QApplication.primaryScreen().availableGeometry()
        self.__mainWindow.resize(min(1560, int(screen.width() * 0.92)),
                                 min(880, int(screen.height() * 0.9)))
        self.__mainWindow.move(screen.center().x() - self.__mainWindow.width() // 2,
                               screen.center().y() - self.__mainWindow.height() // 2)
        # 状态栏：运行状态 + 时钟
        status_bar = self.__mainWindow.statusBar()
        status_bar.setSizeGripEnabled(False)
        status_bar.showMessage('就绪')
        self.busyProgress = QProgressBar()
        self.busyProgress.setRange(0, 0)
        self.busyProgress.setFixedSize(110, 8)
        self.busyProgress.setTextVisible(False)
        self.busyProgress.hide()
        status_bar.addPermanentWidget(self.busyProgress)
        self.clockLabel = QLabel()
        status_bar.addPermanentWidget(self.clockLabel)
        # 时间右侧留白，避免紧贴窗口右边
        clockSpacer = QLabel()
        clockSpacer.setFixedWidth(14)
        clockSpacer.setStyleSheet('background: transparent;')
        status_bar.addPermanentWidget(clockSpacer)
        self._clockTimer = QTimer(self.__mainWindow)
        self._clockTimer.timeout.connect(self._update_clock)
        self._clockTimer.start(1000)
        self._update_clock()

        # 初期化
        self.initContent()
        # 事件绑定
        self.actionSetting()
        # 数据处理
        self.editDataTable()
        # 统一视觉主题（在业务控件创建之后应用）
        apply_theme(self.__mainWindow)
        # 最小尺寸跟随布局实际需要，避免缩小时挤压控件
        hint = self.__mainWindow.minimumSizeHint()
        self.__mainWindow.setMinimumSize(max(1280, hint.width()), max(720, hint.height()))

        # 新增关闭事件处理
        def handle_close_event():
            # 主流板块动态数据今日之前的删除
            # PlateFundServer.deleteType()
            # 删除 PDF/html/png文件
            StockInfoAction.deleteFile()

        # 绑定三种关闭方式
        self.__mainWindow.closeEvent = lambda e: handle_close_event()  # 点击关闭按钮

    def _update_clock(self):
        self.clockLabel.setText(datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

    # 初期化
    def initContent(self):
        def _icon(name):
            icon = QIcon()
            icon.addPixmap(QPixmap(resolvePath(f'_internal/image/{name}')), QIcon.Mode.Normal, QIcon.State.Off)
            return icon

        # 检索按钮Icon设定
        icon1 = _icon('award.svg')
        self.__mainform.stockSubmit.setIcon(icon1)
        # self.__mainform.master_stockSubmit.setIcon(icon1)
        self.__mainform.plateFundSubmit.setIcon(icon1)
        self.__mainform.lncrease_stockSubmit.setIcon(icon1)
        self.__mainform.waring_stockSubmit.setIcon(icon1)
        self.__mainform.notice_stockSubmit.setIcon(icon1)
        self.__mainform.aiStockSubmit.setIcon(icon1)

        # 分类显示按钮Icon设定
        icon = _icon('outFile.svg')
        self.__mainform.stockDialog.setIcon(icon)
        # self.__mainform.showMainCapitalDialog.setIcon(icon)

        # 消除按钮Icon设定
        clearIcon = _icon('del.svg')
        self.__mainform.stockClear.setIcon(clearIcon)
        # self.__mainform.master_stockClear.setIcon(clearIcon)
        self.__mainform.plateFundClear.setIcon(clearIcon)
        self.__mainform.lncrease_stockClear.setIcon(clearIcon)
        self.__mainform.waring_stockClear.setIcon(clearIcon)
        self.__mainform.notice_stockClear.setIcon(clearIcon)
        self.__mainform.aiStockClear.setIcon(clearIcon)

        # 投资按钮Icon设定
        self.__mainform.notice_myself.setIcon(_icon('notice.svg'))

        # 访问key设置
        self.__mainform.passKey = self.passKey
        # 涨停板Tab
        StockInfoAction.stockInfoInitContent(self, self.__mainform)
        # 主流资金Tab
        # MainCapitalAction.mainCapitalInitContent(self, self.__mainform)
        # 板块资金Tab
        PlateFundAction.plateFundInitContent(self, self.__mainform)
        # 涨幅(5%)以上Tab
        IncreaseFiveAction.increaseFiveInitContent(self, self.__mainform)
        # 风险个股Tab
        WaringStockAction.waringStockInitContent(self, self.__mainform)
        # 公告
        NoticesAction.noticesInitContent(self, self.__mainform)
        # AI诊股
        AiStockAction.aiStockInitContent(self, self.__mainform)

    # 事件绑定
    def actionSetting(self):
        # 菜单按钮(事件绑定)
        MenuAction.menuActionSetting(self, self.__mainform)
        # 涨停板Tab(事件绑定)
        StockInfoAction.stockInfoActionSetting(self, self.__mainform)
        # 主力资金Tab(事件绑定)
        # MainCapitalAction.mainCapitalActionSetting(self, self.__mainform)
        # 板块资金Tab(事件绑定)
        PlateFundAction.plateFundActionSetting(self, self.__mainform)
        # 涨幅(5%)以上Tab
        IncreaseFiveAction.increaseFiveActionSetting(self, self.__mainform)
        # 风险个股Tab(事件绑定)
        WaringStockAction.waringStockActionSetting(self, self.__mainform)
        # 公告
        NoticesAction.noticesActionSetting(self, self.__mainform)
        # AI诊股
        AiStockAction.aiStockActionSetting(self, self.__mainform)

    # 数据处理
    def editDataTable(self):
        # 涨停板Tab(数据处理)
        StockInfoAction.editStockTable(self, self.__mainform)
        # 主力资金Tab(数据处理)
        # MainCapitalAction.editMainCapitalTable(self, self.__mainform)
        # 板块资金Tab
        PlateFundAction.editPlateFundTable(self, self.__mainform)
        # 涨幅(5%)以上Tab
        IncreaseFiveAction.editIncreaseFiveTable(self, self.__mainform)
        # 风险个股(数据处理)
        WaringStockAction.editWaringStockTable(self, self.__mainform)
        # 公告数据
        NoticesAction.editNoticeTable(self, self.__mainform)
        # AI诊股
        AiStockAction.editAiStockTable(self, self.__mainform)

    # 主处理
    def run(self):
        global _active_lwlw
        _active_lwlw = self
        try:
            logger.info('应用程序启动了......')
            if self.isOnline == 0:
                app = QApplication(sys.argv)
                self.__init_mainWindow()
                self.settingContent()
                self.__mainWindow.show()
                self.startDataSync()
                try:
                    sys.exit(app.exec())
                finally:
                    # 退出前等待后台同步线程结束，避免线程仍在运行时被销毁
                    self.waitDataSync()
            else:
                self.__init_mainWindow()
                self.settingContent()
                self.__mainWindow.show()
                self.startDataSync()
            logger.info('应用程序退出......')
        except Exception as e:
            logger.error(f'主程序出错误了：{e}')
            raise e

if __name__ == '__main__':
    try:
        # 读取配置文件
        config = configparser.ConfigParser()
        config.read(configPath(), 'utf-8')  # 确保config.ini文件存在
        # 获取服务器URL
        server_url = config.get('ACCESS_SERVER', 'data_url', fallback='http://192.168.56.100:8080/')
        BASE_URL = f"{server_url}wlw"

        # windows打包必须，否则无线重复启动，linux上无须
        multiprocessing.freeze_support()
        qApp = LWLW("WLW", config, 0)
        qApp.run()
    except Exception as ex:
        logger.error(f'主程序出错误了：{ex}')







