# !/usr/bin/env python
# _*_ coding: utf-8 _*_
# @Time : 2025/3/8 19:16
# @Author : 连三保
# @Version: V 1.0
# @File : MenuAction.py
# @desc : 菜单按钮(事件绑定)

import datetime
from functools import partial

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QStatusBar, QMessageBox, QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QTextBrowser, QPushButton,
)
from PyQt6 import QtGui

from WLW.StockBase import DateTimeUtils
from WLW.Database_loader import ProgressWindow
from WLW.Tools.LoggingEx import logger
from WLW.Tools.UiTheme import apply_theme
from WLW.Tools.DialogEx import show_message
from WLW.model import DataOpreationModel

def menuActionSetting(windows, formWigdet):
    # 事件绑定 -- 采集所有
    formWigdet.actionCrawlAll.triggered.connect(partial(ShowProgressWindow, windows, 'ALL'))
    # 事件绑定 -- 日涨停
    formWigdet.actionDailyLimit.triggered.connect(partial(ShowProgressWindow, windows, 'D'))
    # 事件绑定 -- 主力资金
    # formWigdet.actionMainCapital.triggered.connect(partial(ShowProgressWindow, windows, 'M'))
    # 事件绑定 -- 涨幅(5%)以上
    formWigdet.activeIncreaseFive.triggered.connect(partial(ShowProgressWindow, windows, 'I'))
    # 事件绑定 -- 板块资金
    formWigdet.activePlateFund.triggered.connect(partial(ShowProgressWindow, windows, 'P'))
    # 事件绑定 -- 机构持股
    formWigdet.actionStockHolding.triggered.connect(partial(ShowProgressWindow, windows, 'S'))
    # 事件绑定 -- 公告
    formWigdet.actionNotices.triggered.connect(partial(ShowProgressWindow, windows, 'N'))
    # 事件绑定 -- 风险个股
    formWigdet.actionServerData.triggered.connect(partial(addaAtionServerData, windows, 'Q'))
    # 事件绑定 -- 使用说明
    formWigdet.actionHelp.triggered.connect(partial(addaAtionHelp, windows))

# 使用说明
def addaAtionHelp(windows):
    dialog = HelpDialog(windows.mainWindow if hasattr(windows, 'mainWindow') else None)
    dialog.exec()


class HelpDialog(QDialog):
    """使用说明：与主界面一致的卡片式说明窗口。"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('使用说明')
        self.setWindowIcon(QtGui.QIcon('_internal/image/wlw.svg'))
        self.setMinimumSize(680, 560)
        self.resize(780, 660)
        self.setWindowModality(Qt.WindowModality.ApplicationModal)

        root = QVBoxLayout(self)
        root.setContentsMargins(20, 18, 20, 18)
        root.setSpacing(12)

        title = QLabel('使用说明')
        title.setProperty('heading', True)
        sub = QLabel('数据采集、功能说明与版本信息')
        sub.setProperty('subheading', True)
        root.addWidget(title)
        root.addWidget(sub)

        card = QFrame()
        card.setProperty('card', True)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 12, 16, 12)

        self.browser = QTextBrowser()
        self.browser.setOpenExternalLinks(True)
        self.browser.setFrameShape(QFrame.Shape.NoFrame)
        self.browser.setStyleSheet(
            'QTextBrowser{background:transparent;border:none;padding:0;}')
        self.browser.setHtml(self._html())
        card_layout.addWidget(self.browser)
        root.addWidget(card, 1)

        footer = QHBoxLayout()
        footer.setSpacing(10)
        version = QLabel('Version 6.0')
        version.setProperty('subheading', True)
        footer.addWidget(version)
        footer.addStretch(1)
        ok = QPushButton('知道了')
        ok.setFixedSize(110, 38)
        ok.setCursor(Qt.CursorShape.PointingHandCursor)
        ok.clicked.connect(self.accept)
        footer.addWidget(ok)
        root.addLayout(footer)

        apply_theme(self)
        ok.setProperty('kind', 'primary')
        ok.style().unpolish(ok)
        ok.style().polish(ok)

    @staticmethod
    def _html():
        return """
        <style>
          body { color:#334155; font-family:'Microsoft YaHei UI','微软雅黑'; font-size:10pt; }
          h2 { color:#1F2937; font-size:12pt; font-weight:600; margin:16px 0 6px 0; }
          p  { margin:5px 0; line-height:160%; }
          li { margin:4px 0; line-height:160%; }
          .tip { color:#64748B; }
        </style>
        <p class="tip">感谢您选择使用此软件，希望给您带来便利。</p>
        <table width="100%" cellspacing="0" cellpadding="0">
          <tr>
            <td width="34%" valign="top" style="padding-right:18px;">
              <h2 style="margin-top:12px;">数据采集（ST 个股除外）</h2>
              <ul>
                <li>交易日 18:30 之后可以进行数据采集。</li>
                <li>风险个股每月只能执行一次，软件启动时会自动采集。</li>
              </ul>
              <h2>联系方式</h2>
              <p>邮箱：<a href="mailto:981037985@qq.com">981037985@qq.com</a></p>
            </td>
            <td width="66%" valign="top" style="padding-left:18px; border-left:1px solid #E2E8F0;">
              <h2 style="margin-top:12px;">功能说明</h2>
              <p><b>1. 涨停板</b><br>
              统计当日大盘涨停个股、涨停主题及原因等信息；分类显示按涨停主题归类统计，并以图表展示占比。
              单击个股后，可按“表格、折线图、资金流向、数据中心、F10 资料、可视化报告”查看详情，统计结果支持预览和打印。</p>
              <p><b>2. 板块资金 / 概念资金</b><br>
              统计净流入、净流出情况，以条形图和表格形式展示。</p>
              <p><b>3. 涨幅（4%）以上</b><br>
              统计最近 5/10/20/60/120/250 个交易日大盘个股涨幅在 4% 以上的数据，并按交易日、涨幅、股价、上榜统计等条件精确检索。</p>
              <p><b>4. 风险个股</b><br>
              统计最近出现的风险个股，提醒注意避险。</p>
              <p><b>5. 公告</b>：A 股市场个股公告。</p>
              <p><b>6. AI 诊股</b><br>
              结合已检索的数据和您的问题，由大模型辅助分析。</p>
            </td>
          </tr>
        </table>
        """

# 风险个股
def addaAtionServerData(windows, opreationType):
    try:
        yearMonth = datetime.datetime.today().strftime('%Y%m')
        # 交易日期
        yearMonthDom = str(DataOpreationModel.getDataInterval('STOCK_INFO_QUESTION'))
        if yearMonthDom == yearMonth:
            show_message(windows.mainWindow if hasattr(windows, 'mainWindow') else None,
                         '数据采集', '风险个股数据已经是最新的，无需采集！', kind='info')
            return
        data_url = windows.config.get('ACCESS_SERVER', 'data_url')
        # 中国节假日数据采集
        windows.four = ProgressWindow(data_url, opreationType)
        # 允许缩放与最大化（固定大小提示会锁死窗口）
        windows.four.setWindowFlags(
            Qt.WindowType.Window | Qt.WindowType.WindowMinimizeButtonHint
            | Qt.WindowType.WindowMaximizeButtonHint | Qt.WindowType.WindowCloseButtonHint)
        # 阻塞所有窗口操作
        windows.four.setWindowModality(Qt.WindowModality.ApplicationModal)
        windows.four.show()
    except Exception as ex:
        logger.error(f'风险个股处理时，发生错误: {str(ex)}')

# 日涨停/主力资金进度条画面
def ShowProgressWindow(windows, opreationType):
    try:
        data_url = windows.config.get('ACCESS_SERVER', 'data_url')
        # 检查是否可执行
        if show_messagebox(windows, opreationType):
            windows.four = ProgressWindow(data_url, opreationType)
            # 允许缩放与最大化（固定大小提示会锁死窗口）
            windows.four.setWindowFlags(
                Qt.WindowType.Window | Qt.WindowType.WindowMinimizeButtonHint
                | Qt.WindowType.WindowMaximizeButtonHint | Qt.WindowType.WindowCloseButtonHint)
            # 阻塞所有窗口操作
            windows.four.setWindowModality(Qt.WindowModality.ApplicationModal)
            windows.four.show()
    except Exception as ex:
        logger.error(f'ShowProgressWindow 处理{opreationType}时，发生错误: {str(ex)}')

def show_messagebox(windows, opreationType):
    # 板块资金、公告
    if opreationType in ['P', 'N']:
        return True
    conditionHour = '183000'
    hour = DateTimeUtils.nowDateTime().strftime('%H%M%S')
    hourOut = DateTimeUtils.nowDateTime().strftime('%H点%M分%S秒')
    nowDate = DateTimeUtils.nowDateTime().strftime('%Y%m%d')
    # 只有“今天本身是交易日”才限制 18:30 之后采集；用 saleDate() 会把昨天当成今天
    if DateTimeUtils.isBusinessDay(nowDate) and hour < conditionHour:
        show_message(windows.mainWindow if hasattr(windows, 'mainWindow') else None,
                     '数据采集', f'现在时间：{hourOut}，18点30分之后可以执行！', kind='warning')
        return False

    return True
