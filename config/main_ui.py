# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QStackedWidget, QTreeView,
    QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)
from . resources_rc import *
class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1028, 793)
        MainWindow.setMinimumSize(QSize(800, 600))
        self.centeralSheet = QWidget(MainWindow)
        self.centeralSheet.setObjectName(u"centeralSheet")
        self.centeralSheet.setMinimumSize(QSize(0, 0))
        self.centeralSheet.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.centeralSheet.setStyleSheet(u"/* General QWidget styling */\n"
"QWidget {\n"
"    color: rgb(221, 221, 221);\n"
"    font: 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"/* Background styling for the application */\n"
"\n"
"/* Menu box styling */\n"
"#menuBox,\n"
"#menuBox * {\n"
"    background-color: rgb(100, 104, 110);\n"
"	border: none;\n"
"}\n"
"\n"
"/* Toolbox styling */\n"
"#toolBox, \n"
"#toolBox * {\n"
"    background-color: rgb(100, 104, 110);\n"
"    border: none;\n"
"}\n"
"\n"
"/* Extra Left Box */\n"
"#extraleftBox,\n"
"#extraleftBox * {\n"
"    background-color: rgb(80, 85, 90);\n"
" 	border: none;\n"
"}\n"
"\n"
"/* Content Bottom Frame */\n"
"#contentBottomFrame,\n"
"#contentBottomFrame * {\n"
"    background-color: rgb(120, 120, 120);\n"
"}\n"
"\n"
"/* Frame styling */\n"
"#frame_7 {\n"
"    border: 5px solid rgb(255, 255, 255);\n"
"}\n"
"#contentMainiFrame,\n"
"#contentMainFrame * {\n"
"    border: none;\n"
"\n"
"}\n"
"/* Logo frame with image */\n"
"#logoFrame {\n"
"    background-color: rgb(160, 160, 160);\n"
"    background-image: u"
                        "rl(:/images/images/PERMAS_Logo.ico);\n"
"    background-position: center;\n"
"    background-repeat: no-repeat;\n"
"}\n"
"\n"
"/* -------------------------------------------------------------------------- */\n"
"\n"
"/* Menu Buttons */\n"
"\n"
"/* Top Menu Buttons */\n"
"#topMenu .QPushButton {\n"
"    background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    border-left: 18px solid transparent;\n"
"    text-align: left;\n"
"    padding-left: 44px;\n"
"}\n"
"/* Top Menu Buttons */\n"
"#topMenu .QPushButton {\n"
"    background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    border-left: 18px solid transparent;\n"
"    text-align: left;\n"
"    padding-left: 44px;\n"
"}\n"
"#topMenu .QPushButton:hover {\n"
"    background-color: rgb(80, 85, 90); /* Hover state color */\n"
"}\n"
"\n"
"#topMenu .QPushButton:pressed {\n"
"    background-color: rgb(140, 144, 150);\n"
"    color: rgb(255, 255, 255); /* Text color for pressed state"
                        " */\n"
"}\n"
"/* Bottom Menu Buttons */\n"
"#bottomMenu .QPushButton {\n"
"    background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    border-left: 20px solid transparent;\n"
"    background-color: rgb(100, 104, 110); /* Default button color */\n"
"    text-align: left;\n"
"    padding-left: 44px;\n"
"}\n"
"\n"
"#bottomMenu .QPushButton:hover {\n"
"    background-color: rgb(80, 85, 90); /* Hover state color */\n"
"}\n"
"\n"
"#bottomMenu .QPushButton:pressed {\n"
"    background-color: rgb(140, 144, 150);\n"
"    color: rgb(255, 255, 255); /* Text color for pressed state */\n"
"}\n"
"\n"
"/* General Style for Tool Menu Buttons */\n"
"#toolMenu .QPushButton {\n"
"    background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    border-left: 20px solid transparent;\n"
"    background-color: rgb(100, 104, 110); /* Default button color */\n"
"    text-align: left;\n"
"    padding-left: 44px;\n"
"}\n"
"\n"
"/* Hover State for Butto"
                        "ns */\n"
"#toolMenu .QPushButton:hover {\n"
"background-color: rgb(80, 85, 90); /* Hover state color */\n"
"}\n"
"\n"
"/* Pressed State for Buttons */\n"
"#toolMenu .QPushButton:pressed {\n"
"    background-color: rgb(140, 144, 150);\n"
"    color: rgb(255, 255, 255); /* Text color for pressed state */\n"
"}\n"
"\n"
"/* Active/Selected Button Style */\n"
"#toolMenu .QPushButton:checked {\n"
"    background-color: rgb(100, 110, 120); /* Different background for active state */\n"
"    color: rgb(255, 255, 255); /* White text */\n"
"    border-left: 4px solid rgb(0, 150, 100); /* Green accent for active state */\n"
"    font-style: italic; /* Optional italic style for active buttons */\n"
"}\n"
"\n"
"/* Exit Frame Buttons */\n"
"#exitFrame .QPushButton {\n"
"    background-position: center;\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    background-color: rgb(100, 104, 110); /* Default button color */\n"
"    text-align: left;\n"
"    padding-left: 44px;\n"
"}\n"
"\n"
"#exitFrame .QPushButton"
                        ":hover {\n"
"    background-color: rgb(120, 124, 130); /* Hover state color */\n"
"}\n"
"\n"
"#exitFrame .QPushButton:pressed {\n"
"    background-color: rgb(80, 85, 90); /* Pressed state color */\n"
"    color: rgb(255, 255, 255); /* Text color for pressed state */\n"
"}\n"
"\n"
"/* Extra Left Box Frame Buttons */\n"
"#extraleftBox .QPushButton {\n"
"    background-position: 5px center; /* Move the icon almost to the edge */\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    border-left: 5px solid transparent; /* Minimal left border */\n"
"    text-align: left; /* Ensure text alignment is left */\n"
"    background-color: rgb(80, 85, 90); /* Default button color */\n"
"    padding: 10px 15px 10px 5px; /* Top, right, bottom, left padding */\n"
"}\n"
"\n"
"#extraleftBox .QPushButton:hover {\n"
"    background-color: rgb(120, 124, 130); /* Hover state color */\n"
"}\n"
"\n"
"#extraleftBox .QPushButton:pressed {\n"
"    background-color: rgb(110, 114, 120); /* Pressed state color */\n"
"    color"
                        ": rgb(255, 255, 255); /* Text color for pressed state */\n"
"}\n"
"\n"
"/* -------------------------------------------------------------------------- */\n"
"\n"
"/* Frames and Layout */\n"
"\n"
"/* Left Menu Frame */\n"
"#leftMenuFrame {\n"
"    border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Top Logo Info */\n"
"#topLogoInfo {\n"
"    font: 10pt \"Segoe UI\";\n"
"    padding: 5px;            /* Add spacing inside the frame */\n"
"    margin: -2px;            /* Reduce outer space to bring it visually closer */\n"
"    background-color: rgb(100, 104, 110); /* Optional: Add a background color */\n"
"}\n"
"\n"
"/* Title Menu */\n"
"#titleLabel { padding-left: 10px; }\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.verticalLayout = QVBoxLayout(self.centeralSheet)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.bgApp = QFrame(self.centeralSheet)
        self.bgApp.setObjectName(u"bgApp")
        self.bgApp.setMinimumSize(QSize(0, 0))
        self.bgApp.setStyleSheet(u"")
        self.bgApp.setFrameShape(QFrame.NoFrame)
        self.bgApp.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.bgApp)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.menuBox = QFrame(self.bgApp)
        self.menuBox.setObjectName(u"menuBox")
        self.menuBox.setMinimumSize(QSize(60, 0))
        self.menuBox.setMaximumSize(QSize(0, 16777215))
        self.menuBox.setFrameShape(QFrame.NoFrame)
        self.menuBox.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.menuBox)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.topLogoInfo = QFrame(self.menuBox)
        self.topLogoInfo.setObjectName(u"topLogoInfo")
        self.topLogoInfo.setMinimumSize(QSize(0, 50))
        self.topLogoInfo.setMaximumSize(QSize(16777215, 50))
        self.topLogoInfo.setFrameShape(QFrame.StyledPanel)
        self.topLogoInfo.setFrameShadow(QFrame.Raised)
        self.label = QLabel(self.topLogoInfo)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(-1, -1, 60, 50))
        self.label.setLineWidth(0)
        self.label.setPixmap(QPixmap(u":/images/images/images/PERMAS_Logo.ico"))
        self.label.setScaledContents(True)
        self.label.setAlignment(Qt.AlignJustify|Qt.AlignVCenter)
        self.label.setWordWrap(False)
        self.topLabel = QLabel(self.topLogoInfo)
        self.topLabel.setObjectName(u"topLabel")
        self.topLabel.setGeometry(QRect(70, 10, 101, 16))
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.topLabel.setFont(font)
        self.lowLable = QLabel(self.topLogoInfo)
        self.lowLable.setObjectName(u"lowLable")
        self.lowLable.setGeometry(QRect(70, 26, 91, 20))

        self.verticalLayout_2.addWidget(self.topLogoInfo)

        self.menuFrame = QFrame(self.menuBox)
        self.menuFrame.setObjectName(u"menuFrame")
        self.menuFrame.setMinimumSize(QSize(0, 0))
        self.menuFrame.setFrameShape(QFrame.NoFrame)
        self.menuFrame.setFrameShadow(QFrame.Raised)
        self.menuFrame.setLineWidth(1)
        self.verticalLayout_4 = QVBoxLayout(self.menuFrame)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.topMenu = QFrame(self.menuFrame)
        self.topMenu.setObjectName(u"topMenu")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.topMenu.sizePolicy().hasHeightForWidth())
        self.topMenu.setSizePolicy(sizePolicy)
        self.topMenu.setMinimumSize(QSize(0, 0))
        self.topMenu.setMaximumSize(QSize(16777215, 50))
        self.topMenu.setFrameShape(QFrame.StyledPanel)
        self.topMenu.setFrameShadow(QFrame.Raised)
        self.topMenu.setLineWidth(0)
        self.verticalLayout_7 = QVBoxLayout(self.topMenu)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.toggleBtn = QPushButton(self.topMenu)
        self.toggleBtn.setObjectName(u"toggleBtn")
        self.toggleBtn.setMinimumSize(QSize(60, 50))
        self.toggleBtn.setMaximumSize(QSize(16777215, 16777215))
        self.toggleBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggleBtn.setLayoutDirection(Qt.LeftToRight)
        self.toggleBtn.setAutoFillBackground(False)
        self.toggleBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/menu.png);")
        self.toggleBtn.setCheckable(False)
        self.toggleBtn.setAutoRepeat(False)

        self.verticalLayout_7.addWidget(self.toggleBtn)


        self.verticalLayout_4.addWidget(self.topMenu)

        self.bottomMenu = QFrame(self.menuFrame)
        self.bottomMenu.setObjectName(u"bottomMenu")
        self.bottomMenu.setMaximumSize(QSize(16777215, 300))
        self.bottomMenu.setFrameShape(QFrame.NoFrame)
        self.bottomMenu.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.bottomMenu)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.castBtn = QPushButton(self.bottomMenu)
        self.castBtn.setObjectName(u"castBtn")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.castBtn.sizePolicy().hasHeightForWidth())
        self.castBtn.setSizePolicy(sizePolicy1)
        self.castBtn.setMinimumSize(QSize(0, 50))
        self.castBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.castBtn.setAutoFillBackground(False)
        self.castBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/casting.png);")

        self.verticalLayout_6.addWidget(self.castBtn)

        self.topoBtn = QPushButton(self.bottomMenu)
        self.topoBtn.setObjectName(u"topoBtn")
        self.topoBtn.setMinimumSize(QSize(0, 50))
        self.topoBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.topoBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/topo.png);")

        self.verticalLayout_6.addWidget(self.topoBtn)

        self.shapeBtn = QPushButton(self.bottomMenu)
        self.shapeBtn.setObjectName(u"shapeBtn")
        self.shapeBtn.setMinimumSize(QSize(0, 50))
        self.shapeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.shapeBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/shape.png);")

        self.verticalLayout_6.addWidget(self.shapeBtn)

        self.fatigueBtn = QPushButton(self.bottomMenu)
        self.fatigueBtn.setObjectName(u"fatigueBtn")
        self.fatigueBtn.setMinimumSize(QSize(0, 50))
        self.fatigueBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.fatigueBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/fatigue.png);")

        self.verticalLayout_6.addWidget(self.fatigueBtn)

        self.overlaysBtn = QPushButton(self.bottomMenu)
        self.overlaysBtn.setObjectName(u"overlaysBtn")
        self.overlaysBtn.setMinimumSize(QSize(0, 50))
        self.overlaysBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.overlaysBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/overlays.png);")

        self.verticalLayout_6.addWidget(self.overlaysBtn)

        self.experimentBtn = QPushButton(self.bottomMenu)
        self.experimentBtn.setObjectName(u"experimentBtn")
        self.experimentBtn.setMinimumSize(QSize(0, 50))
        self.experimentBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.experimentBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/experiment.png);")

        self.verticalLayout_6.addWidget(self.experimentBtn)


        self.verticalLayout_4.addWidget(self.bottomMenu)

        self.toolMenu = QFrame(self.menuFrame)
        self.toolMenu.setObjectName(u"toolMenu")
        self.toolMenu.setFrameShape(QFrame.StyledPanel)
        self.toolMenu.setFrameShadow(QFrame.Raised)
        self.verticalLayout_28 = QVBoxLayout(self.toolMenu)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.frame_8 = QFrame(self.toolMenu)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setMinimumSize(QSize(50, 0))
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)

        self.verticalLayout_28.addWidget(self.frame_8)

        self.frame_9 = QFrame(self.toolMenu)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setMinimumSize(QSize(60, 50))
        self.frame_9.setMaximumSize(QSize(16777215, 50))
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.verticalLayout_29 = QVBoxLayout(self.frame_9)
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.toolBtn = QPushButton(self.frame_9)
        self.toolBtn.setObjectName(u"toolBtn")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.toolBtn.sizePolicy().hasHeightForWidth())
        self.toolBtn.setSizePolicy(sizePolicy2)
        self.toolBtn.setMinimumSize(QSize(0, 50))
        self.toolBtn.setMaximumSize(QSize(16777215, 16777215))
        self.toolBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/tools.png);")

        self.verticalLayout_29.addWidget(self.toolBtn)


        self.verticalLayout_28.addWidget(self.frame_9)


        self.verticalLayout_4.addWidget(self.toolMenu)


        self.verticalLayout_2.addWidget(self.menuFrame)


        self.horizontalLayout.addWidget(self.menuBox)

        self.extraleftBox = QFrame(self.bgApp)
        self.extraleftBox.setObjectName(u"extraleftBox")
        self.extraleftBox.setMinimumSize(QSize(0, 0))
        self.extraleftBox.setMaximumSize(QSize(0, 16777215))
        self.extraleftBox.setStyleSheet(u"")
        self.extraleftBox.setFrameShape(QFrame.NoFrame)
        self.extraleftBox.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.extraleftBox)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(self.extraleftBox)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.castingSubMenu = QWidget()
        self.castingSubMenu.setObjectName(u"castingSubMenu")
        self.castingSubMenu.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout_8 = QVBoxLayout(self.castingSubMenu)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.castingSubMenuFrame1 = QFrame(self.castingSubMenu)
        self.castingSubMenuFrame1.setObjectName(u"castingSubMenuFrame1")
        self.castingSubMenuFrame1.setMinimumSize(QSize(0, 50))
        self.castingSubMenuFrame1.setMaximumSize(QSize(546456, 50))
        self.castingSubMenuFrame1.setStyleSheet(u"background-color: rgb(120, 124, 140);")
        self.castingSubMenuFrame1.setFrameShape(QFrame.StyledPanel)
        self.castingSubMenuFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.castingSubMenuFrame1)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(-1, 0, 0, 0)
        self.label_4 = QLabel(self.castingSubMenuFrame1)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_4.addWidget(self.label_4)


        self.verticalLayout_8.addWidget(self.castingSubMenuFrame1)

        self.castingSubMenuFrame2 = QFrame(self.castingSubMenu)
        self.castingSubMenuFrame2.setObjectName(u"castingSubMenuFrame2")
        self.castingSubMenuFrame2.setStyleSheet(u"")
        self.castingSubMenuFrame2.setFrameShape(QFrame.StyledPanel)
        self.castingSubMenuFrame2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.castingSubMenuFrame2)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.castingSubBtnFrame = QFrame(self.castingSubMenuFrame2)
        self.castingSubBtnFrame.setObjectName(u"castingSubBtnFrame")
        self.castingSubBtnFrame.setMinimumSize(QSize(200, 300))
        self.castingSubBtnFrame.setMaximumSize(QSize(16777215, 300))
        self.castingSubBtnFrame.setStyleSheet(u"")
        self.castingSubBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.castingSubBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.castingSubBtnFrame)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.castBtn1 = QPushButton(self.castingSubBtnFrame)
        self.castBtn1.setObjectName(u"castBtn1")
        self.castBtn1.setMinimumSize(QSize(10, 50))
        self.castBtn1.setMaximumSize(QSize(16777215, 16777215))
        self.castBtn1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_13.addWidget(self.castBtn1)

        self.castBtn2 = QPushButton(self.castingSubBtnFrame)
        self.castBtn2.setObjectName(u"castBtn2")
        self.castBtn2.setMinimumSize(QSize(0, 50))
        self.castBtn2.setMaximumSize(QSize(16777215, 16777215))
        self.castBtn2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_13.addWidget(self.castBtn2)

        self.castBtn3 = QPushButton(self.castingSubBtnFrame)
        self.castBtn3.setObjectName(u"castBtn3")
        self.castBtn3.setMinimumSize(QSize(0, 50))
        self.castBtn3.setMaximumSize(QSize(16777215, 16777215))
        self.castBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_13.addWidget(self.castBtn3)

        self.castBtn4 = QPushButton(self.castingSubBtnFrame)
        self.castBtn4.setObjectName(u"castBtn4")
        self.castBtn4.setMinimumSize(QSize(0, 50))
        self.castBtn4.setMaximumSize(QSize(16777215, 16777215))
        self.castBtn4.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_13.addWidget(self.castBtn4)

        self.castBtn5 = QPushButton(self.castingSubBtnFrame)
        self.castBtn5.setObjectName(u"castBtn5")
        self.castBtn5.setMinimumSize(QSize(0, 50))
        self.castBtn5.setMaximumSize(QSize(16777215, 16777215))
        self.castBtn5.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_13.addWidget(self.castBtn5)

        self.castBtn6 = QPushButton(self.castingSubBtnFrame)
        self.castBtn6.setObjectName(u"castBtn6")
        self.castBtn6.setMinimumSize(QSize(0, 50))
        self.castBtn6.setMaximumSize(QSize(16777215, 16777215))
        self.castBtn6.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_13.addWidget(self.castBtn6)


        self.verticalLayout_12.addWidget(self.castingSubBtnFrame)

        self.frame_3 = QFrame(self.castingSubMenuFrame2)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)

        self.verticalLayout_12.addWidget(self.frame_3)


        self.verticalLayout_8.addWidget(self.castingSubMenuFrame2)

        self.stackedWidget.addWidget(self.castingSubMenu)
        self.topoSubMenu = QWidget()
        self.topoSubMenu.setObjectName(u"topoSubMenu")
        self.verticalLayout_9 = QVBoxLayout(self.topoSubMenu)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.topoSubMenuFrame1 = QFrame(self.topoSubMenu)
        self.topoSubMenuFrame1.setObjectName(u"topoSubMenuFrame1")
        self.topoSubMenuFrame1.setMinimumSize(QSize(0, 50))
        self.topoSubMenuFrame1.setMaximumSize(QSize(16777215, 50))
        self.topoSubMenuFrame1.setStyleSheet(u"background-color: rgb(120, 124, 140);")
        self.topoSubMenuFrame1.setFrameShape(QFrame.StyledPanel)
        self.topoSubMenuFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.topoSubMenuFrame1)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(-1, 0, 0, 0)
        self.label_6 = QLabel(self.topoSubMenuFrame1)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_6.addWidget(self.label_6)


        self.verticalLayout_9.addWidget(self.topoSubMenuFrame1)

        self.topoSubMenuFrame2 = QFrame(self.topoSubMenu)
        self.topoSubMenuFrame2.setObjectName(u"topoSubMenuFrame2")
        self.topoSubMenuFrame2.setFrameShape(QFrame.StyledPanel)
        self.topoSubMenuFrame2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.topoSubMenuFrame2)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.topoSubBtnFrame = QFrame(self.topoSubMenuFrame2)
        self.topoSubBtnFrame.setObjectName(u"topoSubBtnFrame")
        self.topoSubBtnFrame.setMinimumSize(QSize(0, 150))
        self.topoSubBtnFrame.setMaximumSize(QSize(16777215, 150))
        self.topoSubBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.topoSubBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_14 = QVBoxLayout(self.topoSubBtnFrame)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.topoBtn1 = QPushButton(self.topoSubBtnFrame)
        self.topoBtn1.setObjectName(u"topoBtn1")
        self.topoBtn1.setMinimumSize(QSize(0, 50))

        self.verticalLayout_14.addWidget(self.topoBtn1)

        self.topoBtn2 = QPushButton(self.topoSubBtnFrame)
        self.topoBtn2.setObjectName(u"topoBtn2")
        self.topoBtn2.setMinimumSize(QSize(0, 50))

        self.verticalLayout_14.addWidget(self.topoBtn2)

        self.topoBtn3 = QPushButton(self.topoSubBtnFrame)
        self.topoBtn3.setObjectName(u"topoBtn3")
        self.topoBtn3.setMinimumSize(QSize(0, 50))

        self.verticalLayout_14.addWidget(self.topoBtn3)


        self.verticalLayout_11.addWidget(self.topoSubBtnFrame)

        self.frame_2 = QFrame(self.topoSubMenuFrame2)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)

        self.verticalLayout_11.addWidget(self.frame_2)


        self.verticalLayout_9.addWidget(self.topoSubMenuFrame2)

        self.stackedWidget.addWidget(self.topoSubMenu)
        self.shapeSubMenu = QWidget()
        self.shapeSubMenu.setObjectName(u"shapeSubMenu")
        self.shapeSubMenu.setMinimumSize(QSize(0, 0))
        self.verticalLayout_10 = QVBoxLayout(self.shapeSubMenu)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.shapeSubMenuFrame1 = QFrame(self.shapeSubMenu)
        self.shapeSubMenuFrame1.setObjectName(u"shapeSubMenuFrame1")
        self.shapeSubMenuFrame1.setMaximumSize(QSize(16777215, 50))
        self.shapeSubMenuFrame1.setStyleSheet(u"background-color: rgb(120, 124, 140);")
        self.shapeSubMenuFrame1.setFrameShape(QFrame.StyledPanel)
        self.shapeSubMenuFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.shapeSubMenuFrame1)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(9, 0, 0, 0)
        self.label_5 = QLabel(self.shapeSubMenuFrame1)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_5.addWidget(self.label_5)


        self.verticalLayout_10.addWidget(self.shapeSubMenuFrame1)

        self.shapeSubMenuFrame2 = QFrame(self.shapeSubMenu)
        self.shapeSubMenuFrame2.setObjectName(u"shapeSubMenuFrame2")
        self.shapeSubMenuFrame2.setFrameShape(QFrame.StyledPanel)
        self.shapeSubMenuFrame2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_15 = QVBoxLayout(self.shapeSubMenuFrame2)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.shapeBtnFrame = QFrame(self.shapeSubMenuFrame2)
        self.shapeBtnFrame.setObjectName(u"shapeBtnFrame")
        self.shapeBtnFrame.setMaximumSize(QSize(16777215, 150))
        self.shapeBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.shapeBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.shapeBtnFrame)
        self.verticalLayout_16.setSpacing(0)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.shaoeBtn1 = QPushButton(self.shapeBtnFrame)
        self.shaoeBtn1.setObjectName(u"shaoeBtn1")
        self.shaoeBtn1.setMinimumSize(QSize(0, 50))

        self.verticalLayout_16.addWidget(self.shaoeBtn1)

        self.shapeBtn2 = QPushButton(self.shapeBtnFrame)
        self.shapeBtn2.setObjectName(u"shapeBtn2")
        self.shapeBtn2.setMinimumSize(QSize(0, 50))

        self.verticalLayout_16.addWidget(self.shapeBtn2)

        self.shapeBtn3 = QPushButton(self.shapeBtnFrame)
        self.shapeBtn3.setObjectName(u"shapeBtn3")
        self.shapeBtn3.setMinimumSize(QSize(0, 50))

        self.verticalLayout_16.addWidget(self.shapeBtn3)


        self.verticalLayout_15.addWidget(self.shapeBtnFrame)

        self.frame_6 = QFrame(self.shapeSubMenuFrame2)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)

        self.verticalLayout_15.addWidget(self.frame_6)


        self.verticalLayout_10.addWidget(self.shapeSubMenuFrame2)

        self.stackedWidget.addWidget(self.shapeSubMenu)
        self.fatigueSubMenu = QWidget()
        self.fatigueSubMenu.setObjectName(u"fatigueSubMenu")
        self.verticalLayout_17 = QVBoxLayout(self.fatigueSubMenu)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.fatigueSubMenuFrame1 = QFrame(self.fatigueSubMenu)
        self.fatigueSubMenuFrame1.setObjectName(u"fatigueSubMenuFrame1")
        self.fatigueSubMenuFrame1.setMinimumSize(QSize(0, 50))
        self.fatigueSubMenuFrame1.setMaximumSize(QSize(16777215, 50))
        self.fatigueSubMenuFrame1.setStyleSheet(u"background-color: rgb(120, 124, 140);")
        self.fatigueSubMenuFrame1.setFrameShape(QFrame.StyledPanel)
        self.fatigueSubMenuFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.fatigueSubMenuFrame1)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(-1, 0, 0, 0)
        self.label_3 = QLabel(self.fatigueSubMenuFrame1)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_7.addWidget(self.label_3)


        self.verticalLayout_17.addWidget(self.fatigueSubMenuFrame1)

        self.fatigueSubMenuFrame2 = QFrame(self.fatigueSubMenu)
        self.fatigueSubMenuFrame2.setObjectName(u"fatigueSubMenuFrame2")
        self.fatigueSubMenuFrame2.setMaximumSize(QSize(16777215, 16777215))
        self.fatigueSubMenuFrame2.setFrameShape(QFrame.StyledPanel)
        self.fatigueSubMenuFrame2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.fatigueSubMenuFrame2)
        self.verticalLayout_18.setSpacing(0)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.fatigueBtnFrame = QFrame(self.fatigueSubMenuFrame2)
        self.fatigueBtnFrame.setObjectName(u"fatigueBtnFrame")
        self.fatigueBtnFrame.setMaximumSize(QSize(16777215, 150))
        self.fatigueBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.fatigueBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.fatigueBtnFrame)
        self.verticalLayout_19.setSpacing(0)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.fatBtn1 = QPushButton(self.fatigueBtnFrame)
        self.fatBtn1.setObjectName(u"fatBtn1")
        self.fatBtn1.setMinimumSize(QSize(0, 50))

        self.verticalLayout_19.addWidget(self.fatBtn1)

        self.fatBtn2 = QPushButton(self.fatigueBtnFrame)
        self.fatBtn2.setObjectName(u"fatBtn2")
        self.fatBtn2.setMinimumSize(QSize(0, 50))

        self.verticalLayout_19.addWidget(self.fatBtn2)

        self.fatBtn3 = QPushButton(self.fatigueBtnFrame)
        self.fatBtn3.setObjectName(u"fatBtn3")
        self.fatBtn3.setMinimumSize(QSize(0, 50))

        self.verticalLayout_19.addWidget(self.fatBtn3)


        self.verticalLayout_18.addWidget(self.fatigueBtnFrame)

        self.frame_10 = QFrame(self.fatigueSubMenuFrame2)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setFrameShape(QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Raised)

        self.verticalLayout_18.addWidget(self.frame_10)


        self.verticalLayout_17.addWidget(self.fatigueSubMenuFrame2)

        self.stackedWidget.addWidget(self.fatigueSubMenu)
        self.overlaysSubMenu = QWidget()
        self.overlaysSubMenu.setObjectName(u"overlaysSubMenu")
        self.stackedWidget.addWidget(self.overlaysSubMenu)
        self.experimentSubMenu = QWidget()
        self.experimentSubMenu.setObjectName(u"experimentSubMenu")
        self.stackedWidget.addWidget(self.experimentSubMenu)
        self.toolsSubMenu = QWidget()
        self.toolsSubMenu.setObjectName(u"toolsSubMenu")
        self.verticalLayout_21 = QVBoxLayout(self.toolsSubMenu)
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.toolsSubMenuFrame1 = QFrame(self.toolsSubMenu)
        self.toolsSubMenuFrame1.setObjectName(u"toolsSubMenuFrame1")
        self.toolsSubMenuFrame1.setMinimumSize(QSize(0, 50))
        self.toolsSubMenuFrame1.setMaximumSize(QSize(16777215, 50))
        self.toolsSubMenuFrame1.setStyleSheet(u"background-color: rgb(120, 124, 140);")
        self.toolsSubMenuFrame1.setFrameShape(QFrame.StyledPanel)
        self.toolsSubMenuFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.toolsSubMenuFrame1)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_8 = QLabel(self.toolsSubMenuFrame1)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_10.addWidget(self.label_8)


        self.verticalLayout_21.addWidget(self.toolsSubMenuFrame1)

        self.toolSubMenuFrame2 = QFrame(self.toolsSubMenu)
        self.toolSubMenuFrame2.setObjectName(u"toolSubMenuFrame2")
        self.toolSubMenuFrame2.setFrameShape(QFrame.StyledPanel)
        self.toolSubMenuFrame2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_22 = QVBoxLayout(self.toolSubMenuFrame2)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.toolBtnFrame = QFrame(self.toolSubMenuFrame2)
        self.toolBtnFrame.setObjectName(u"toolBtnFrame")
        self.toolBtnFrame.setMaximumSize(QSize(16777215, 150))
        self.toolBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.toolBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_23 = QVBoxLayout(self.toolBtnFrame)
        self.verticalLayout_23.setSpacing(0)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.toolBtn1 = QPushButton(self.toolBtnFrame)
        self.toolBtn1.setObjectName(u"toolBtn1")
        self.toolBtn1.setMinimumSize(QSize(0, 50))

        self.verticalLayout_23.addWidget(self.toolBtn1)

        self.toolBtn3 = QPushButton(self.toolBtnFrame)
        self.toolBtn3.setObjectName(u"toolBtn3")
        self.toolBtn3.setMinimumSize(QSize(0, 50))

        self.verticalLayout_23.addWidget(self.toolBtn3)

        self.toolBtn2 = QPushButton(self.toolBtnFrame)
        self.toolBtn2.setObjectName(u"toolBtn2")
        self.toolBtn2.setMinimumSize(QSize(0, 50))

        self.verticalLayout_23.addWidget(self.toolBtn2)


        self.verticalLayout_22.addWidget(self.toolBtnFrame)

        self.frame_4 = QFrame(self.toolSubMenuFrame2)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)

        self.verticalLayout_22.addWidget(self.frame_4)


        self.verticalLayout_21.addWidget(self.toolSubMenuFrame2)

        self.stackedWidget.addWidget(self.toolsSubMenu)

        self.verticalLayout_5.addWidget(self.stackedWidget)


        self.horizontalLayout.addWidget(self.extraleftBox)

        self.contentBox = QFrame(self.bgApp)
        self.contentBox.setObjectName(u"contentBox")
        self.contentBox.setMinimumSize(QSize(0, 0))
        self.contentBox.setFrameShape(QFrame.NoFrame)
        self.contentBox.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.contentBox)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.toolBox = QFrame(self.contentBox)
        self.toolBox.setObjectName(u"toolBox")
        self.toolBox.setMinimumSize(QSize(0, 50))
        self.toolBox.setMaximumSize(QSize(16777215, 50))
        self.toolBox.setStyleSheet(u"")
        self.toolBox.setFrameShape(QFrame.StyledPanel)
        self.toolBox.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.toolBox)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.titleFrame = QFrame(self.toolBox)
        self.titleFrame.setObjectName(u"titleFrame")
        self.titleFrame.setMinimumSize(QSize(500, 0))
        self.titleFrame.setMaximumSize(QSize(5555555, 16777215))
        self.titleFrame.setFrameShape(QFrame.StyledPanel)
        self.titleFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.titleFrame)
        self.horizontalLayout_11.setSpacing(0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.titelLabel = QLabel(self.titleFrame)
        self.titelLabel.setObjectName(u"titelLabel")

        self.horizontalLayout_11.addWidget(self.titelLabel)


        self.horizontalLayout_2.addWidget(self.titleFrame)

        self.exitFrame = QFrame(self.toolBox)
        self.exitFrame.setObjectName(u"exitFrame")
        self.exitFrame.setMinimumSize(QSize(120, 0))
        self.exitFrame.setMaximumSize(QSize(120, 16777215))
        self.exitFrame.setFrameShape(QFrame.StyledPanel)
        self.exitFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.exitFrame)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.minimBtn = QPushButton(self.exitFrame)
        self.minimBtn.setObjectName(u"minimBtn")
        self.minimBtn.setMinimumSize(QSize(30, 30))
        self.minimBtn.setMaximumSize(QSize(30, 30))
        self.minimBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.minimBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/minimize.png);")

        self.horizontalLayout_3.addWidget(self.minimBtn)

        self.maximBtn = QPushButton(self.exitFrame)
        self.maximBtn.setObjectName(u"maximBtn")
        self.maximBtn.setMinimumSize(QSize(30, 30))
        self.maximBtn.setMaximumSize(QSize(30, 30))
        self.maximBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.maximBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/resize.png);")

        self.horizontalLayout_3.addWidget(self.maximBtn)

        self.exitBtn = QPushButton(self.exitFrame)
        self.exitBtn.setObjectName(u"exitBtn")
        self.exitBtn.setMinimumSize(QSize(30, 30))
        self.exitBtn.setMaximumSize(QSize(30, 30))
        self.exitBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.exitBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/reject.png);")

        self.horizontalLayout_3.addWidget(self.exitBtn)


        self.horizontalLayout_2.addWidget(self.exitFrame)


        self.verticalLayout_3.addWidget(self.toolBox)

        self.contentMainFrame = QFrame(self.contentBox)
        self.contentMainFrame.setObjectName(u"contentMainFrame")
        self.contentMainFrame.setMinimumSize(QSize(0, 0))
        self.contentMainFrame.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.contentMainFrame.setFrameShape(QFrame.StyledPanel)
        self.contentMainFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_20 = QVBoxLayout(self.contentMainFrame)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_2 = QStackedWidget(self.contentMainFrame)
        self.stackedWidget_2.setObjectName(u"stackedWidget_2")
        self.homePage = QWidget()
        self.homePage.setObjectName(u"homePage")
        self.horizontalLayout_9 = QHBoxLayout(self.homePage)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_7 = QLabel(self.homePage)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"background-image: url(:/icon/images/logo/mainLogo.jpg);\n"
"background-repeat: no-repeat;\n"
"background-position: center center;")
        self.label_7.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_9.addWidget(self.label_7)

        self.stackedWidget_2.addWidget(self.homePage)
        self.topologyPlot = QWidget()
        self.topologyPlot.setObjectName(u"topologyPlot")
        self.topologyPlot.setStyleSheet(u"/* Base QTreeView Styling */\n"
"QTreeView {\n"
"    background-color: rgb(40, 44, 52);  /* Darker background for better contrast */\n"
"    border: 1px solid rgb(64, 69, 82);\n"
"    border-radius: 8px;\n"
"    padding: 8px;\n"
"    font-size: 14px;\n"
"    color: rgb(220, 220, 220);  /* Lighter text color */\n"
"    selection-background-color: rgb(61, 90, 254);\n"
"    font-family: \"Segoe UI\", Arial, sans-serif;\n"
"}\n"
"\n"
"/* Item Styling */\n"
"QTreeView::item {\n"
"    padding: 8px;\n"
"    border-radius: 4px;\n"
"    margin: 3px 0;\n"
"    min-height: 30px;\n"
"}\n"
"\n"
"/* Hover State */\n"
"QTreeView::item:hover {\n"
"    background-color: rgba(61, 90, 254, 0.2);  /* Semi-transparent blue */\n"
"    border: 1px solid rgba(61, 90, 254, 0.3);\n"
"}\n"
"\n"
"/* Selected State */\n"
"QTreeView::item:selected {\n"
"    background-color: rgb(61, 90, 254);\n"
"    color: white;\n"
"    border: none;\n"
"}\n"
"\n"
"/* Selected + Hover State */\n"
"QTreeView::item:selected:hover {\n"
"    background-color"
                        ": rgb(71, 100, 255);\n"
"}\n"
"\n"
"/* Branch (Arrow) Styling */\n"
"QTreeView::branch {\n"
"    background-color: transparent;\n"
"    padding-left: 8px;\n"
"}\n"
"\n"
"QTreeView::branch:has-children:!has-siblings:closed,\n"
"QTreeView::branch:closed:has-children:has-siblings {\n"
"    image: url(:/icons/right-arrow.png);  /* Make sure to have these icons */\n"
"}\n"
"\n"
"QTreeView::branch:open:has-children:!has-siblings,\n"
"QTreeView::branch:open:has-children:has-siblings {\n"
"    image: url(:/icons/down-arrow.png);  /* Make sure to have these icons */\n"
"}\n"
"\n"
"/* Header Styling */\n"
"QHeaderView::section {\n"
"    background-color: rgb(30, 34, 42);  /* Slightly darker than background */\n"
"    color: rgb(220, 220, 220);\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-right: 1px solid rgb(64, 69, 82);\n"
"    border-bottom: 1px solid rgb(64, 69, 82);\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QHeaderView::section:hover {\n"
"    background-color: rgb(45, 49, 57);\n"
"}\n"
"\n"
"/* Scrol"
                        "lbar Styling */\n"
"QTreeView QScrollBar:vertical {\n"
"    background: rgb(30, 34, 42);\n"
"    width: 12px;\n"
"    margin: 0;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle:vertical {\n"
"    background: rgb(61, 90, 254);\n"
"    border-radius: 6px;\n"
"    min-height: 30px;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle:vertical:hover {\n"
"    background: rgb(71, 100, 255);\n"
"}\n"
"\n"
"QTreeView QScrollBar::add-line:vertical,\n"
"QTreeView QScrollBar::sub-line:vertical {\n"
"    height: 0px;\n"
"}\n"
"\n"
"/* Grid Lines */\n"
"QTreeView::item {\n"
"    border-bottom: 1px solid rgba(64, 69, 82, 0.5);\n"
"}\n"
"\n"
"/* Alternate Row Colors */\n"
"QTreeView::item:alternate {\n"
"    background-color: rgb(45, 49, 57);\n"
"}\n"
"\n"
"/* Focus Indication */\n"
"QTreeView:focus {\n"
"    border: 2px solid rgb(61, 90, 254);\n"
"}\n"
"\n"
"/* Disabled State */\n"
"QTreeView:disabled {\n"
"    background-color: rgb(35, 39, 47);\n"
"    color: rgb(140, 140, 140);\n"
"}\n"
"\n"
"/* Column Siz"
                        "ing */\n"
"QTreeView QHeaderView {\n"
"    min-height: 40px;\n"
"}\n"
"\n"
"QTreeView QHeaderView::section:first {\n"
"    border-top-left-radius: 8px;\n"
"}\n"
"\n"
"QTreeView QHeaderView::section:last {\n"
"    border-top-right-radius: 8px;\n"
"    border-right: none;\n"
"}\n"
"\n"
"QPushButton {\n"
"    /* Align icon or background image at the center without repetition */\n"
"    \n"
"    background-repeat: no-repeat;\n"
"\n"
"    /* Button appearance */\n"
"    border: 1px solid rgb(200, 200, 205); /* Subtle border for definition */\n"
"    border-radius: 8px; /* Smooth, rounded corners */\n"
"    background-color: rgb(230, 230, 235); /* Light background color */\n"
"    \n"
"    /* Text settings */\n"
"    text-align: center; /* Align text to the left */\n"
"    padding-left: 0; /* Add space for text positioning */\n"
"    color: rgb(50, 50, 55); /* Dark text for clear readability */\n"
"}\n"
"\n"
"/* Hover State */\n"
"QPushButton:hover {\n"
"    background-color: rgb(210, 215, 220); /* Darken background"
                        " slightly on hover */\n"
"    color: rgb(30, 30, 35); /* Use darker text for better contrast */\n"
"}\n"
"\n"
"/* Pressed State */\n"
"QPushButton:pressed {\n"
"    background-color: rgb(180, 185, 190); /* Darker background to indicate pressing */\n"
"    color: rgb(70, 70, 75); /* Subtly dim text for pressed state feedback */\n"
"}\n"
"\n"
"/* Checked State (For toggle buttons) */\n"
"QPushButton:checked {\n"
"    background-color: rgb(200, 205, 210); /* Moderate active state color */\n"
"    color: rgb(30, 30, 35); /* Maintain legible text with a slightly bold feel */\n"
"}\n"
"")
        self.horizontalLayout_12 = QHBoxLayout(self.topologyPlot)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.topologyView = QFrame(self.topologyPlot)
        self.topologyView.setObjectName(u"topologyView")
        self.topologyView.setFrameShape(QFrame.StyledPanel)
        self.topologyView.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.topologyView)
        self.horizontalLayout_14.setSpacing(0)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.topoPlotToolView = QFrame(self.topologyView)
        self.topoPlotToolView.setObjectName(u"topoPlotToolView")
        self.topoPlotToolView.setMinimumSize(QSize(250, 0))
        self.topoPlotToolView.setMaximumSize(QSize(250, 16777215))
        self.topoPlotToolView.setFrameShape(QFrame.StyledPanel)
        self.topoPlotToolView.setFrameShadow(QFrame.Raised)
        self.verticalLayout_31 = QVBoxLayout(self.topoPlotToolView)
        self.verticalLayout_31.setSpacing(0)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.verticalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.topoPlotToolView1_2 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView1_2.setObjectName(u"topoPlotToolView1_2")
        self.topoPlotToolView1_2.setMaximumSize(QSize(16777215, 50))
        self.topoPlotToolView1_2.setFrameShape(QFrame.StyledPanel)
        self.topoPlotToolView1_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_32 = QVBoxLayout(self.topoPlotToolView1_2)
        self.verticalLayout_32.setSpacing(0)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_32.setContentsMargins(0, 0, 0, 0)
        self.topoPlotImportFile = QPushButton(self.topoPlotToolView1_2)
        self.topoPlotImportFile.setObjectName(u"topoPlotImportFile")
        sizePolicy2.setHeightForWidth(self.topoPlotImportFile.sizePolicy().hasHeightForWidth())
        self.topoPlotImportFile.setSizePolicy(sizePolicy2)
        self.topoPlotImportFile.setMinimumSize(QSize(0, 50))
        self.topoPlotImportFile.setMaximumSize(QSize(250, 50))
        self.topoPlotImportFile.setFont(font)

        self.verticalLayout_32.addWidget(self.topoPlotImportFile)


        self.verticalLayout_31.addWidget(self.topoPlotToolView1_2)

        self.topoPlotToolView2_2 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView2_2.setObjectName(u"topoPlotToolView2_2")
        self.topoPlotToolView2_2.setMinimumSize(QSize(0, 250))
        self.topoPlotToolView2_2.setMaximumSize(QSize(16777215, 250))
        self.topoPlotToolView2_2.setFrameShape(QFrame.StyledPanel)
        self.topoPlotToolView2_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_33 = QVBoxLayout(self.topoPlotToolView2_2)
        self.verticalLayout_33.setSpacing(0)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.verticalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.TopoPlotTreeView = QTreeWidget(self.topoPlotToolView2_2)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setText(0, u"1");
        self.TopoPlotTreeView.setHeaderItem(__qtreewidgetitem)
        self.TopoPlotTreeView.setObjectName(u"TopoPlotTreeView")

        self.verticalLayout_33.addWidget(self.TopoPlotTreeView)


        self.verticalLayout_31.addWidget(self.topoPlotToolView2_2)

        self.frame_14 = QFrame(self.topoPlotToolView)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setMinimumSize(QSize(0, 100))
        self.frame_14.setMaximumSize(QSize(16777215, 100))
        self.frame_14.setFrameShape(QFrame.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.gridLayout = QGridLayout(self.frame_14)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.topoPlotRemoveEntry = QPushButton(self.frame_14)
        self.topoPlotRemoveEntry.setObjectName(u"topoPlotRemoveEntry")
        self.topoPlotRemoveEntry.setMaximumSize(QSize(125, 50))

        self.gridLayout.addWidget(self.topoPlotRemoveEntry, 3, 0, 1, 1)

        self.topoPlotDeleteEntry = QPushButton(self.frame_14)
        self.topoPlotDeleteEntry.setObjectName(u"topoPlotDeleteEntry")
        self.topoPlotDeleteEntry.setMaximumSize(QSize(125, 50))

        self.gridLayout.addWidget(self.topoPlotDeleteEntry, 3, 2, 1, 1)

        self.topoPlotselectall = QPushButton(self.frame_14)
        self.topoPlotselectall.setObjectName(u"topoPlotselectall")
        self.topoPlotselectall.setMinimumSize(QSize(125, 0))
        self.topoPlotselectall.setMaximumSize(QSize(125, 50))

        self.gridLayout.addWidget(self.topoPlotselectall, 0, 2, 1, 1)

        self.topoPlotselectnone = QPushButton(self.frame_14)
        self.topoPlotselectnone.setObjectName(u"topoPlotselectnone")
        self.topoPlotselectnone.setMaximumSize(QSize(125, 50))

        self.gridLayout.addWidget(self.topoPlotselectnone, 0, 0, 1, 1)


        self.verticalLayout_31.addWidget(self.frame_14)

        self.topoPlotToolView3 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView3.setObjectName(u"topoPlotToolView3")
        self.topoPlotToolView3.setFrameShape(QFrame.StyledPanel)
        self.topoPlotToolView3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_34 = QVBoxLayout(self.topoPlotToolView3)
        self.verticalLayout_34.setSpacing(0)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.verticalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.frame_15 = QFrame(self.topoPlotToolView3)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setFrameShape(QFrame.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_12 = QLabel(self.frame_15)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_18.addWidget(self.label_12)

        self.topoFileComboBox = QComboBox(self.frame_15)
        self.topoFileComboBox.setObjectName(u"topoFileComboBox")

        self.horizontalLayout_18.addWidget(self.topoFileComboBox)


        self.verticalLayout_34.addWidget(self.frame_15)

        self.frame_11 = QFrame(self.topoPlotToolView3)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_15 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_9 = QLabel(self.frame_11)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_15.addWidget(self.label_9)

        self.topoXComboBox = QComboBox(self.frame_11)
        self.topoXComboBox.setObjectName(u"topoXComboBox")

        self.horizontalLayout_15.addWidget(self.topoXComboBox)


        self.verticalLayout_34.addWidget(self.frame_11)

        self.frame_12 = QFrame(self.topoPlotToolView3)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_10 = QLabel(self.frame_12)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_16.addWidget(self.label_10)

        self.topoYComboBox = QComboBox(self.frame_12)
        self.topoYComboBox.setObjectName(u"topoYComboBox")

        self.horizontalLayout_16.addWidget(self.topoYComboBox)


        self.verticalLayout_34.addWidget(self.frame_12)

        self.frame_13 = QFrame(self.topoPlotToolView3)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_17 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_11 = QLabel(self.frame_13)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_17.addWidget(self.label_11)

        self.topoZComboBox = QComboBox(self.frame_13)
        self.topoZComboBox.setObjectName(u"topoZComboBox")

        self.horizontalLayout_17.addWidget(self.topoZComboBox)


        self.verticalLayout_34.addWidget(self.frame_13)


        self.verticalLayout_31.addWidget(self.topoPlotToolView3)

        self.topoPlotToolView4 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView4.setObjectName(u"topoPlotToolView4")
        self.topoPlotToolView4.setMaximumSize(QSize(16777215, 50))
        self.topoPlotToolView4.setFrameShape(QFrame.StyledPanel)
        self.topoPlotToolView4.setFrameShadow(QFrame.Raised)
        self.verticalLayout_35 = QVBoxLayout(self.topoPlotToolView4)
        self.verticalLayout_35.setSpacing(0)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.verticalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.pushButton_2 = QPushButton(self.topoPlotToolView4)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(0, 50))

        self.verticalLayout_35.addWidget(self.pushButton_2)


        self.verticalLayout_31.addWidget(self.topoPlotToolView4)


        self.horizontalLayout_14.addWidget(self.topoPlotToolView)

        self.topoPlotPlotView = QFrame(self.topologyView)
        self.topoPlotPlotView.setObjectName(u"topoPlotPlotView")
        self.topoPlotPlotView.setFrameShape(QFrame.StyledPanel)
        self.topoPlotPlotView.setFrameShadow(QFrame.Raised)
        self.verticalLayout_30 = QVBoxLayout(self.topoPlotPlotView)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")

        self.horizontalLayout_14.addWidget(self.topoPlotPlotView)


        self.horizontalLayout_12.addWidget(self.topologyView)

        self.stackedWidget_2.addWidget(self.topologyPlot)
        self.coatingCompPage = QWidget()
        self.coatingCompPage.setObjectName(u"coatingCompPage")
        self.stackedWidget_2.addWidget(self.coatingCompPage)
        self.furnaceCompPage = QWidget()
        self.furnaceCompPage.setObjectName(u"furnaceCompPage")
        self.stackedWidget_2.addWidget(self.furnaceCompPage)
        self.loadToolsPage = QWidget()
        self.loadToolsPage.setObjectName(u"loadToolsPage")
        self.loadToolsPage.setStyleSheet(u"/* -------------------------------------------------------------------------- */\n"
"/* QTreeView Styling */\n"
"/* Base QTreeView Styling */\n"
"QTreeView {\n"
"    background-color: rgb(110, 114, 120);  /* Matches your app's theme */\n"
"    border: 1px solid rgb(64, 64, 64);\n"
"    border-radius: 4px;\n"
"    padding: 5px;\n"
"    font-size: 13px;\n"
"    color: rgb(110, 110, 110);  /* White text for better visibility */\n"
"}\n"
"\n"
"/* Item Styling */\n"
"QTreeView::item {\n"
"    padding: 5px;\n"
"    border-radius: 2px;\n"
"    margin: 2px 0;\n"
"    min-height: 25px;\n"
"}\n"
"\n"
"/* Hover State */\n"
"QTreeView::item:hover {\n"
"    background-color: rgb(120, 124, 130);\n"
"    border: 1px solid rgb(80, 80, 80);\n"
"}\n"
"\n"
"/* Selected State */\n"
"QTreeView::item:selected {\n"
"    background-color: rgb(80, 85, 90);\n"
"    color: rgb(255, 255, 255);\n"
"    border: none;\n"
"}\n"
"\n"
"/* Selected + Hover State */\n"
"QTreeView::item:selected:hover {\n"
"    background-color: rgb(90, 95, 100);"
                        "\n"
"}\n"
"\n"
"/* Branch (Arrow) Styling */\n"
"QTreeView::branch {\n"
"    background-color: transparent;\n"
"    padding-left: 5px;\n"
"}\n"
"\n"
"QTreeView::branch:has-siblings:!adjoins-item {\n"
"    border-image: url(vline.png) 0;\n"
"}\n"
"\n"
"QTreeView::branch:has-siblings:adjoins-item {\n"
"    border-image: url(branch-more.png) 0;\n"
"}\n"
"\n"
"QTreeView::branch:!has-children:!has-siblings:adjoins-item {\n"
"    border-image: url(branch-end.png) 0;\n"
"}\n"
"\n"
"/* Header Styling */\n"
"QHeaderView::section {\n"
"    background-color: rgb(100, 104, 110);\n"
"    color: rgb(255, 255, 255);\n"
"    padding: 5px;\n"
"    border: 1px solid rgb(64, 64, 64);\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QHeaderView::section:hover {\n"
"    background-color: rgb(110, 114, 120);\n"
"}\n"
"\n"
"/* Scrollbar Styling */\n"
"QTreeView QScrollBar:vertical {\n"
"    background: rgb(100, 104, 110);\n"
"    width: 10px;\n"
"    margin: 0;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle:vertical {\n"
"    background: rgb"
                        "(80, 85, 90);\n"
"    border-radius: 5px;\n"
"    min-height: 20px;\n"
"}\n"
"\n"
"QTreeView QScrollBar::handle:vertical:hover {\n"
"    background: rgb(90, 95, 100);\n"
"}\n"
"\n"
"QTreeView QScrollBar::add-line:vertical,\n"
"QTreeView QScrollBar::sub-line:vertical {\n"
"    height: 0px;\n"
"}\n"
"\n"
"/* Alternate Row Colors */\n"
"QTreeView::item:alternate {\n"
"    background-color: rgb(100, 104, 110);\n"
"}\n"
"\n"
"/* Focus Indication */\n"
"QTreeView:focus {\n"
"    border: 1px solid rgb(80, 85, 90);\n"
"}\n"
"\n"
"/* Disabled State */\n"
"QTreeView:disabled {\n"
"    background-color: rgb(90, 94, 100);\n"
"    color: rgb(180, 180, 180);\n"
"}\n"
"\n"
"/* -------------------------------------------------------------------------- */")
        self.horizontalLayout_13 = QHBoxLayout(self.loadToolsPage)
        self.horizontalLayout_13.setSpacing(0)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.driveTreeFrame = QFrame(self.loadToolsPage)
        self.driveTreeFrame.setObjectName(u"driveTreeFrame")
        self.driveTreeFrame.setStyleSheet(u"")
        self.driveTreeFrame.setFrameShape(QFrame.StyledPanel)
        self.driveTreeFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_27 = QVBoxLayout(self.driveTreeFrame)
        self.verticalLayout_27.setSpacing(0)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.driveTreeView = QTreeView(self.driveTreeFrame)
        self.driveTreeView.setObjectName(u"driveTreeView")
        self.driveTreeView.setStyleSheet(u"\n"
"            QTreeView {\n"
"                background-color: #f5f5f5;\n"
"                alternate-background-color: #e8e8e8;\n"
"                border: 1px solid #ccc;\n"
"            }\n"
"            QTreeView::item:hover {\n"
"                background-color: #d0eaff;\n"
"                color: #000;\n"
"            }\n"
"            QTreeView::item:selected {\n"
"                background-color: #a0c4ff;\n"
"                color: #000;\n"
"}")

        self.verticalLayout_27.addWidget(self.driveTreeView)


        self.horizontalLayout_13.addWidget(self.driveTreeFrame)

        self.toolLoadFrame = QFrame(self.loadToolsPage)
        self.toolLoadFrame.setObjectName(u"toolLoadFrame")
        self.toolLoadFrame.setMinimumSize(QSize(50, 0))
        self.toolLoadFrame.setMaximumSize(QSize(50, 16777215))
        self.toolLoadFrame.setFrameShape(QFrame.StyledPanel)
        self.toolLoadFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_24 = QVBoxLayout(self.toolLoadFrame)
        self.verticalLayout_24.setSpacing(0)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.toolLoadFrame)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)

        self.verticalLayout_24.addWidget(self.frame)

        self.frame_5 = QFrame(self.toolLoadFrame)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(0, 0))
        self.frame_5.setMaximumSize(QSize(16777215, 250))
        self.frame_5.setStyleSheet(u"/* Frame 5 Buttons */\n"
"#frame_5 .QPushButton {\n"
"    background-position: center; /* Center align background or icon */\n"
"    background-repeat: no-repeat; /* Prevent repeating background */\n"
"    border: 1px solid rgb(200, 200, 205); /* Lighter border color */\n"
"    border-radius: 8px; /* Slightly rounded corners */\n"
"    background-color: rgb(230, 230, 235); /* Light default button color */\n"
"    text-align: left; /* Align text to the left */\n"
"    padding-left: 48px; /* Adjust padding for text */\n"
"    color: rgb(50, 50, 55); /* Darker text for contrast */\n"
"}\n"
"\n"
"/* Hover State for Frame 5 Buttons */\n"
"#frame_5 .QPushButton:hover {\n"
"    background-color: rgb(210, 215, 220); /* Slightly darker hover color */\n"
"    color: rgb(30, 30, 35); /* Slightly darker text on hover */\n"
"}\n"
"\n"
"/* Pressed State for Frame 5 Buttons */\n"
"#frame_5 .QPushButton:pressed {\n"
"    background-color: rgb(180, 185, 190); /* Darker pressed state color */\n"
"    color: rgb(70, 70, 75); /* "
                        "Dimmer text for pressed state */\n"
"}\n"
"\n"
"/* Active State (Optional, for toggle buttons) */\n"
"#frame_5 .QPushButton:checked {\n"
"    background-color: rgb(200, 205, 210); /* Light active state color */\n"
"    color: rgb(30, 30, 35); /* Keep text readable and slightly bold */\n"
"}\n"
"")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.verticalLayout_25 = QVBoxLayout(self.frame_5)
        self.verticalLayout_25.setSpacing(5)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalLayout_25.setContentsMargins(5, 5, 5, 5)
        self.importToolBtn = QPushButton(self.frame_5)
        self.importToolBtn.setObjectName(u"importToolBtn")
        self.importToolBtn.setMinimumSize(QSize(0, 40))
        self.importToolBtn.setMaximumSize(QSize(16777215, 40))
        self.importToolBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.importToolBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/load.png);")

        self.verticalLayout_25.addWidget(self.importToolBtn)

        self.deleteToolBtn = QPushButton(self.frame_5)
        self.deleteToolBtn.setObjectName(u"deleteToolBtn")
        self.deleteToolBtn.setMinimumSize(QSize(0, 40))
        self.deleteToolBtn.setMaximumSize(QSize(16777215, 40))
        self.deleteToolBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.deleteToolBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/delete.png);")

        self.verticalLayout_25.addWidget(self.deleteToolBtn)

        self.clearToolBtn = QPushButton(self.frame_5)
        self.clearToolBtn.setObjectName(u"clearToolBtn")
        self.clearToolBtn.setMinimumSize(QSize(0, 40))
        self.clearToolBtn.setMaximumSize(QSize(16777215, 40))
        self.clearToolBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.clearToolBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/broom.png);")

        self.verticalLayout_25.addWidget(self.clearToolBtn)

        self.saveToolBtn = QPushButton(self.frame_5)
        self.saveToolBtn.setObjectName(u"saveToolBtn")
        self.saveToolBtn.setMinimumSize(QSize(0, 40))
        self.saveToolBtn.setMaximumSize(QSize(1561651, 40))
        self.saveToolBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.saveToolBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/diskette.png);")

        self.verticalLayout_25.addWidget(self.saveToolBtn)

        self.infoToolBtn = QPushButton(self.frame_5)
        self.infoToolBtn.setObjectName(u"infoToolBtn")
        self.infoToolBtn.setMinimumSize(QSize(0, 40))
        self.infoToolBtn.setMaximumSize(QSize(50, 40))
        self.infoToolBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.infoToolBtn.setStyleSheet(u"\n"
"background-image: url(:/icon/images/logo/questions.png);")

        self.verticalLayout_25.addWidget(self.infoToolBtn)


        self.verticalLayout_24.addWidget(self.frame_5)

        self.frame_7 = QFrame(self.toolLoadFrame)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)

        self.verticalLayout_24.addWidget(self.frame_7)


        self.horizontalLayout_13.addWidget(self.toolLoadFrame)

        self.loadTreeFrame = QFrame(self.loadToolsPage)
        self.loadTreeFrame.setObjectName(u"loadTreeFrame")
        self.loadTreeFrame.setStyleSheet(u"")
        self.loadTreeFrame.setFrameShape(QFrame.StyledPanel)
        self.loadTreeFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_26 = QVBoxLayout(self.loadTreeFrame)
        self.verticalLayout_26.setSpacing(0)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.loadTreeView = QTreeView(self.loadTreeFrame)
        self.loadTreeView.setObjectName(u"loadTreeView")
        self.loadTreeView.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.ArrowCursor))
        self.loadTreeView.setStyleSheet(u"\n"
"            QTreeView {\n"
"                background-color: #f5f5f5;\n"
"                alternate-background-color: #e8e8e8;\n"
"                border: 1px solid #ccc;\n"
"            }\n"
"            QTreeView::item:hover {\n"
"                background-color: #d0eaff;\n"
"                color: #000;\n"
"            }\n"
"            QTreeView::item:selected {\n"
"                background-color: #a0c4ff;\n"
"                color: #000;\n"
"            }\n"
"")

        self.verticalLayout_26.addWidget(self.loadTreeView)


        self.horizontalLayout_13.addWidget(self.loadTreeFrame)

        self.stackedWidget_2.addWidget(self.loadToolsPage)

        self.verticalLayout_20.addWidget(self.stackedWidget_2)


        self.verticalLayout_3.addWidget(self.contentMainFrame)

        self.contentBottomFrame = QFrame(self.contentBox)
        self.contentBottomFrame.setObjectName(u"contentBottomFrame")
        self.contentBottomFrame.setMinimumSize(QSize(0, 20))
        self.contentBottomFrame.setMaximumSize(QSize(16777215, 20))
        self.contentBottomFrame.setStyleSheet(u"")
        self.contentBottomFrame.setFrameShape(QFrame.StyledPanel)
        self.contentBottomFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.contentBottomFrame)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.contentBottomFrame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setLayoutDirection(Qt.LeftToRight)
        self.label_2.setStyleSheet(u"QLabel {\n"
"    text-align: right;\n"
"}")

        self.horizontalLayout_8.addWidget(self.label_2)

        self.frame_size_grip = QFrame(self.contentBottomFrame)
        self.frame_size_grip.setObjectName(u"frame_size_grip")
        self.frame_size_grip.setMaximumSize(QSize(20, 16777215))
        self.frame_size_grip.setFrameShape(QFrame.StyledPanel)
        self.frame_size_grip.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_8.addWidget(self.frame_size_grip)


        self.verticalLayout_3.addWidget(self.contentBottomFrame)


        self.horizontalLayout.addWidget(self.contentBox)


        self.verticalLayout.addWidget(self.bgApp)

        MainWindow.setCentralWidget(self.centeralSheet)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(6)
        self.stackedWidget_2.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText("")
        self.topLabel.setText(QCoreApplication.translate("MainWindow", u"GJSlim Platform", None))
        self.lowLable.setText(QCoreApplication.translate("MainWindow", u"Modern Style", None))
        self.toggleBtn.setText(QCoreApplication.translate("MainWindow", u"To hide", None))
        self.castBtn.setText(QCoreApplication.translate("MainWindow", u"Casting Operation", None))
        self.topoBtn.setText(QCoreApplication.translate("MainWindow", u"Topology Optimization", None))
        self.shapeBtn.setText(QCoreApplication.translate("MainWindow", u"Shape Optimization", None))
        self.fatigueBtn.setText(QCoreApplication.translate("MainWindow", u"Fatigue Analysis", None))
        self.overlaysBtn.setText(QCoreApplication.translate("MainWindow", u"Simulation Overlays", None))
        self.experimentBtn.setText(QCoreApplication.translate("MainWindow", u"Experiment Validation", None))
        self.toolBtn.setText(QCoreApplication.translate("MainWindow", u"Tools", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u" Casting Operation", None))
        self.castBtn1.setText(QCoreApplication.translate("MainWindow", u"Coating Comparison", None))
        self.castBtn2.setText(QCoreApplication.translate("MainWindow", u"Furnace Comparison", None))
        self.castBtn3.setText(QCoreApplication.translate("MainWindow", u"Casting Simulation", None))
        self.castBtn4.setText(QCoreApplication.translate("MainWindow", u"Cast Test1", None))
        self.castBtn5.setText(QCoreApplication.translate("MainWindow", u"Cast Test2", None))
        self.castBtn6.setText(QCoreApplication.translate("MainWindow", u"Cast Test3", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Topology Optimization", None))
        self.topoBtn1.setText(QCoreApplication.translate("MainWindow", u"Topo Test 1", None))
        self.topoBtn2.setText(QCoreApplication.translate("MainWindow", u"Topo Test 2", None))
        self.topoBtn3.setText(QCoreApplication.translate("MainWindow", u"Topo Test 3", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Shape Optimization", None))
        self.shaoeBtn1.setText(QCoreApplication.translate("MainWindow", u"Shape Test1", None))
        self.shapeBtn2.setText(QCoreApplication.translate("MainWindow", u"Shape Test 2", None))
        self.shapeBtn3.setText(QCoreApplication.translate("MainWindow", u"Shape Test 3", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Fatigue Analysis", None))
        self.fatBtn1.setText(QCoreApplication.translate("MainWindow", u"Fatigue Test 1", None))
        self.fatBtn2.setText(QCoreApplication.translate("MainWindow", u"Fatigue Test 2", None))
        self.fatBtn3.setText(QCoreApplication.translate("MainWindow", u"Fatigue Test 3", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Tools", None))
        self.toolBtn1.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.toolBtn3.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.toolBtn2.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.titelLabel.setText("")
        self.minimBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.maximBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.exitBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.label_7.setText("")
        self.topoPlotImportFile.setText(QCoreApplication.translate("MainWindow", u"Import Files", None))
        self.topoPlotRemoveEntry.setText(QCoreApplication.translate("MainWindow", u"Remove", None))
        self.topoPlotDeleteEntry.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.topoPlotselectall.setText(QCoreApplication.translate("MainWindow", u"Select All", None))
        self.topoPlotselectnone.setText(QCoreApplication.translate("MainWindow", u"Select None", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"File", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"X-axes", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Y-axes", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Z-axes", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Plot", None))
        self.importToolBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.deleteToolBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.clearToolBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.saveToolBtn.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.infoToolBtn.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"v1.0.0", None))
    # retranslateUi

