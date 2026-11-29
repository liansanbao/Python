# Form implementation generated from reading ui file 'mainCapitalDialog.ui'
# Reworked for WLW: responsive splitter layout + shared light theme.
# Object names are preserved so the existing action code keeps working.

from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_mainCapitalDialog(object):
    def setupUi(self, mainCapitalDialog):
        mainCapitalDialog.setObjectName("mainCapitalDialog")
        mainCapitalDialog.resize(1400, 820)
        mainCapitalDialog.setMinimumSize(1120, 640)

        self.centralwidget = QtWidgets.QWidget(parent=mainCapitalDialog)
        self.centralwidget.setObjectName("mainCapitalDialogCentral")
        mainCapitalDialog.setCentralWidget(self.centralwidget)

        self.mainLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.mainLayout.setContentsMargins(14, 12, 14, 12)
        self.mainLayout.setSpacing(10)
        self.mainLayout.setObjectName("mainLayout")

        # ---------- 主体：左树 + 右内容 ----------
        self.bodySplitter = QtWidgets.QSplitter(parent=self.centralwidget)
        self.bodySplitter.setObjectName("bodySplitter")
        self.bodySplitter.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.bodySplitter.setChildrenCollapsible(False)
        self.bodySplitter.setHandleWidth(8)

        self.mainCapitalTree = QtWidgets.QTreeView(parent=self.bodySplitter)
        self.mainCapitalTree.setObjectName("mainCapitalTree")
        self.mainCapitalTree.setMinimumWidth(300)
        self.mainCapitalTree.setAlternatingRowColors(True)
        self.mainCapitalTree.setUniformRowHeights(True)
        self.mainCapitalTree.header().setHighlightSections(False)
        self.mainCapitalTree.header().setStretchLastSection(False)
        self.mainCapitalTree.header().setDefaultAlignment(QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignVCenter)

        self.scrollArea = QtWidgets.QScrollArea(parent=self.bodySplitter)
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.scrollArea.setObjectName("scrollArea")

        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scrollAreaWidgetContents.setObjectName("scrollAreaWidgetContents")
        self.scrollAreaContentsLayout = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents)
        self.scrollAreaContentsLayout.setContentsMargins(0, 0, 0, 0)
        self.scrollAreaContentsLayout.setSpacing(0)

        self.verticalStackedWidget = QtWidgets.QStackedWidget(parent=self.scrollAreaWidgetContents)
        self.verticalStackedWidget.setObjectName("verticalStackedWidget")
        self.verticalStackedWidget.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)

        # 表格页
        self.pageOne = QtWidgets.QWidget()
        self.pageOne.setObjectName("pageOne")
        self.pageOneLayout = QtWidgets.QVBoxLayout(self.pageOne)
        self.pageOneLayout.setContentsMargins(0, 0, 0, 0)
        self.pageOneLayout.setSpacing(0)
        self.tableView = QtWidgets.QTableView(parent=self.pageOne)
        self.tableView.setObjectName("tableView")
        self.pageOneLayout.addWidget(self.tableView)
        self.verticalStackedWidget.addWidget(self.pageOne)

        # 图表 / 网页页
        self.pageTwo = QtWidgets.QWidget()
        self.pageTwo.setObjectName("pageTwo")
        self.pageTwoLayout = QtWidgets.QVBoxLayout(self.pageTwo)
        self.pageTwoLayout.setContentsMargins(0, 0, 0, 0)
        self.pageTwoLayout.setSpacing(0)
        self.verticalLayoutWidget = QtWidgets.QWidget(parent=self.pageTwo)
        self.verticalLayoutWidget.setObjectName("verticalLayoutWidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.pageTwoLayout.addWidget(self.verticalLayoutWidget)
        self.verticalStackedWidget.addWidget(self.pageTwo)

        # 详情页
        self.pageThree = QtWidgets.QWidget()
        self.pageThree.setObjectName("pageThree")
        self.pageThreeLayout = QtWidgets.QVBoxLayout(self.pageThree)
        self.pageThreeLayout.setContentsMargins(0, 0, 0, 0)
        self.pageThreeLayout.setSpacing(0)
        self.verticalLayoutWidget_2 = QtWidgets.QWidget(parent=self.pageThree)
        self.verticalLayoutWidget_2.setObjectName("verticalLayoutWidget_2")
        self.detailInfo = QtWidgets.QVBoxLayout(self.verticalLayoutWidget_2)
        self.detailInfo.setContentsMargins(0, 0, 0, 0)
        self.detailInfo.setSpacing(0)
        self.pageThreeLayout.addWidget(self.verticalLayoutWidget_2)
        self.verticalStackedWidget.addWidget(self.pageThree)

        self.scrollAreaContentsLayout.addWidget(self.verticalStackedWidget)
        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.treeCard = QtWidgets.QFrame(parent=self.bodySplitter)
        self.treeCard.setObjectName("treeCard")
        self.treeCard.setProperty("card", True)
        self.treeCard.setMinimumWidth(300)
        self.treeCardLayout = QtWidgets.QVBoxLayout(self.treeCard)
        self.treeCardLayout.setContentsMargins(6, 6, 6, 6)
        self.treeCardLayout.setSpacing(0)
        self.treeCardLayout.addWidget(self.mainCapitalTree)

        self.contentCard = QtWidgets.QFrame(parent=self.bodySplitter)
        self.contentCard.setObjectName("contentCard")
        self.contentCard.setProperty("card", True)
        self.contentCardLayout = QtWidgets.QVBoxLayout(self.contentCard)
        self.contentCardLayout.setContentsMargins(6, 6, 6, 6)
        self.contentCardLayout.setSpacing(0)
        self.contentCardLayout.addWidget(self.scrollArea)

        self.bodySplitter.addWidget(self.treeCard)
        self.bodySplitter.addWidget(self.contentCard)
        self.bodySplitter.setStretchFactor(0, 0)
        self.bodySplitter.setStretchFactor(1, 1)
        # 左侧树卡片固定宽度，并禁用中间拖拽手柄
        self.treeCard.setFixedWidth(330)
        splitterHandle = self.bodySplitter.handle(1)
        splitterHandle.setEnabled(False)
        splitterHandle.setCursor(QtCore.Qt.CursorShape.ArrowCursor)
        # 手柄颜色与页面底色一致，避免中间出现一条灰色竖条
        splitterHandle.setStyleSheet("background: transparent; border: none;")
        self.bodySplitter.setStyleSheet("QSplitter::handle { background: transparent; border: none; }")
        self.bodySplitter.setSizes([330, 1040])
        self.mainLayout.addWidget(self.bodySplitter, 1)

        # ---------- 底部操作条 ----------
        self.bottomBar = QtWidgets.QWidget(parent=self.centralwidget)
        self.bottomBar.setObjectName("bottomBar")
        self.bottomLayout = QtWidgets.QHBoxLayout(self.bottomBar)
        self.bottomLayout.setContentsMargins(0, 0, 0, 0)
        self.bottomLayout.setSpacing(10)

        self.showType = QtWidgets.QComboBox(parent=self.bottomBar)
        self.showType.setObjectName("showType")
        self.showType.setMinimumWidth(128)
        self.showType.setMaximumWidth(170)

        self.nav_option = QtWidgets.QLabel(parent=self.bottomBar)
        self.nav_option.setObjectName("nav_option")
        self.nav_option.setText("")
        self.nav_option.setTextInteractionFlags(
            QtCore.Qt.TextInteractionFlag.TextSelectableByKeyboard
            | QtCore.Qt.TextInteractionFlag.TextSelectableByMouse)
        self.nav_option.setSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                     QtWidgets.QSizePolicy.Policy.Preferred)

        self.allSshyCharts = QtWidgets.QPushButton(parent=self.bottomBar)
        self.allSshyCharts.setObjectName("allSshyCharts")
        self.allSshyCharts.setMinimumWidth(96)

        self.printPreview = QtWidgets.QPushButton(parent=self.bottomBar)
        self.printPreview.setObjectName("printPreview")
        self.printPreview.setMinimumWidth(84)

        self.printDialog = QtWidgets.QPushButton(parent=self.bottomBar)
        self.printDialog.setObjectName("printDialog")
        self.printDialog.setMinimumWidth(84)

        self.bottomLayout.addWidget(self.showType, 0)
        self.bottomLayout.addWidget(self.nav_option, 1)
        self.bottomLayout.addWidget(self.allSshyCharts, 0)
        self.bottomLayout.addWidget(self.printPreview, 0)
        self.bottomLayout.addWidget(self.printDialog, 0)
        self.mainLayout.addWidget(self.bottomBar, 0)

        # 保留原名控件（原界面里存在，但业务未使用），不占布局
        self.undoView = QtWidgets.QUndoView(parent=mainCapitalDialog)
        self.undoView.setObjectName("undoView")
        self.undoView.hide()

        self.retranslateUi(mainCapitalDialog)
        self.verticalStackedWidget.setCurrentIndex(1)
        QtCore.QMetaObject.connectSlotsByName(mainCapitalDialog)

    def retranslateUi(self, mainCapitalDialog):
        _translate = QtCore.QCoreApplication.translate
        mainCapitalDialog.setWindowTitle(_translate("mainCapitalDialog", "Form"))
        self.allSshyCharts.setText(_translate("mainCapitalDialog", "所有行业"))
        self.printDialog.setText(_translate("mainCapitalDialog", "打印"))
        self.printDialog.setShortcut(_translate("mainCapitalDialog", "Ctrl+P"))
        self.printPreview.setText(_translate("mainCapitalDialog", "预览"))
        self.printPreview.setShortcut(_translate("mainCapitalDialog", "Ctrl+W"))
