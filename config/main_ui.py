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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox,
    QFrame, QGridLayout, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QRadioButton, QScrollBar, QSizePolicy,
    QStackedWidget, QTabWidget, QTableView, QTableWidget,
    QTableWidgetItem, QTreeView, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget)
from . import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1163, 887)
        MainWindow.setMinimumSize(QSize(800, 600))
        MainWindow.setStyleSheet(u"")
        self.centeralSheet = QWidget(MainWindow)
        self.centeralSheet.setObjectName(u"centeralSheet")
        self.centeralSheet.setMinimumSize(QSize(0, 0))
        self.centeralSheet.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.centeralSheet.setStyleSheet(u"/* General QWidget styling */\n"
"QWidget {\n"
"    color: rgb(0,0,0);\n"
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
"    background-image: url(:/ima"
                        "ges/images/PERMAS_Logo.ico);\n"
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
"\n"
"\n"
"#topMenu .QPushButton:hover {\n"
"    background-color: rgb(80, 85, 90); /* Hover state color */\n"
"}\n"
"\n"
"#topMenu .QPushButton:pressed {\n"
"    background-color: rgb(140, 144, 150);\n"
"    color: rgb(255, 255, 255); /* Text color for pressed state */\n"
"}\n"
"/* Bottom Menu Buttons */\n"
"#bottomMenu .QPushButton {\n"
"    background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"    border: none;\n"
"    border-left: 20px solid transparent;\n"
"    background-color: rgb(100, 104, 11"
                        "0); /* Default button color */\n"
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
"/* Hover State for Buttons */\n"
"#toolMenu .QPushButton:hover {\n"
"background-color: rgb(80, 85, 90); /* Hover state color */\n"
"}\n"
"\n"
"/* Pressed State for Buttons */\n"
"#toolMenu .QPushButton:pressed {\n"
"    background-color: rgb(140, 144, 150);\n"
"    color: rgb(255, 25"
                        "5, 255); /* Text color for pressed state */\n"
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
"#exitFrame .QPushButton:hover {\n"
"    background-color: rgb(120, 124, 130); /* Hover state color */\n"
"}\n"
"\n"
"#exitFrame .QPushButton:pressed {\n"
"    background-color: rgb(80, 85, 90); /* Pressed state color */\n"
"    color: rgb(255, 255, 255); /* Text color for pressed st"
                        "ate */\n"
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
"    color: rgb(255, 255, 255); /* Text color for pressed state */\n"
"}\n"
"\n"
"/* -------------------------------------------------------------------------- */\n"
"\n"
"/* Frames and Layout */\n"
"\n"
"/* Left Menu Frame */\n"
"#leftMenuFrame {\n"
"    border-top: 3p"
                        "x solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Top Logo Info */\n"
"#topLogoInfo {\n"
"    font: 10pt \"Segoe UI\";\n"
"    padding: 5px;            /* Add spacing inside the frame */\n"
"    margin: -2px;            /* Reduce outer space to bring it visually closer */\n"
"    background-color: rgb(100, 104, 110); /* Optional: Add a background color */\n"
"}\n"
"/* -------------------------------------------------------------------------- */\n"
"\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"   SPINBOX (clean, normal size)\n"
"   \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"QSpinBox, QDoubleSpinBox {\n"
"    padding: 1px 18px 1px 6px;\n"
"    border: 1px solid #d0d5dd;\n"
"    border-radius: 4px;\n"
"    background: #fff;\n"
"    font-family: \"Consolas\", \"Courier New\", monospace; /* stable digits */\n"
"    font-size: 12px;\n"
"}\n"
"QSpinBox:focus, QDoubleSpinBox:focus { border: 1px solid #2563eb; }\n"
"\n"
"\n"
"\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"   SCROLLBARS (visible, modern)\n"
"   \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"   ScrollBar Styling (improved usability)\n"
"  "
                        " \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* \u2500\u2500 Easier-to-grab scrollbars \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"QScrollBar:vertical {\n"
"    background: #f1f1f1;      /* visible track */\n"
"    width: 18px;              /* wider track = easier grab */\n"
"    margin: 2px;\n"
"    border-radius: 9px;\n"
"}\n"
"QScrollBar:horizontal {\n"
"    background: #f1f1f1;\n"
"    height: 18px;\n"
"    margin: 2px;\n"
"    border-radius: 9px;\n"
"}\n"
"\n"
"/* Handle (thumb) with larger hitbox via transparent border */\n"
"QScrollBar::handle:vertical,\n"
"QScrollBar::handle:horizontal {\n"
"    background: #6b7280;                "
                        "/* opaque, high contrast */\n"
"    border-radius: 9px;\n"
"    min-height: 48px;                    /* never tiny */\n"
"    min-width: 48px;\n"
"    border: 4px solid transparent;       /* expands clickable area */\n"
"    background-clip: padding;            /* keep color inside after border */\n"
"}\n"
"\n"
"/* Strong feedback */\n"
"QScrollBar::handle:vertical:hover,\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #2563eb;\n"
"}\n"
"QScrollBar::handle:vertical:pressed,\n"
"QScrollBar::handle:horizontal:pressed {\n"
"    background: #1e40af;\n"
"}\n"
"\n"
"/* Optional: extra tolerance when hovering (virtually \u201cthicker\u201d) */\n"
"QScrollBar::handle:vertical:hover { margin-left: -2px; margin-right: -2px; }\n"
"QScrollBar::handle:horizontal:hover { margin-top: -2px; margin-bottom: -2px; }\n"
"\n"
"/* Hide arrow buttons/fillers */\n"
"QScrollBar::add-line, QScrollBar::sub-line,\n"
"QScrollBar::add-page, QScrollBar::sub-page {\n"
"    background: none; border: none;\n"
"    width: 0; heigh"
                        "t: 0;\n"
"}\n"
"\n"
"")
        self.horizontalLayout_15 = QHBoxLayout(self.centeralSheet)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.bgApp = QFrame(self.centeralSheet)
        self.bgApp.setObjectName(u"bgApp")
        self.bgApp.setMinimumSize(QSize(0, 0))
        self.bgApp.setStyleSheet(u"QToolTip {\n"
"    background-color: #ffffe0;        /* Light yellow background */\n"
"    background-image: none;           /* \ud83d\udeab Ensure no background image is shown */\n"
"    color: black;                     /* Tooltip text color */\n"
"    border: 1px solid #666666;        /* Dark border for contrast */\n"
"    padding: 6px;                     /* Internal spacing */\n"
"    font: 10pt \"Segoe UI\";            /* Font style */\n"
"    border-radius: 4px;               /* Rounded corners */\n"
"}\n"
"\n"
"\n"
"QGroupBox {\n"
"    border: 1px solid #dcdcdc !important;\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    left: 5px;    \n"
"    bottom:4px;                 /* move horizontally */\n"
"}\n"
"\n"
"")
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
        self.bottomMenu.setMaximumSize(QSize(16777215, 200))
        self.bottomMenu.setFrameShape(QFrame.NoFrame)
        self.bottomMenu.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.bottomMenu)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.topoBtn = QPushButton(self.bottomMenu)
        self.topoBtn.setObjectName(u"topoBtn")
        self.topoBtn.setMinimumSize(QSize(0, 50))
        self.topoBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.topoBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/topo.png);")

        self.verticalLayout_6.addWidget(self.topoBtn)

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
        self.extraleftBox.setStyleSheet(u"#extraleftBox * {\n"
"    color: white;\n"
"}")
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
        self.castingSubBtnFrame.setMinimumSize(QSize(200, 100))
        self.castingSubBtnFrame.setMaximumSize(QSize(16777215, 100))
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
        self.topoSubBtnFrame.setStyleSheet(u"")
        self.topoSubBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.topoSubBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_14 = QVBoxLayout(self.topoSubBtnFrame)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.topoBtn2 = QPushButton(self.topoSubBtnFrame)
        self.topoBtn2.setObjectName(u"topoBtn2")
        self.topoBtn2.setMinimumSize(QSize(0, 50))
        self.topoBtn2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_14.addWidget(self.topoBtn2)

        self.topoBtn1 = QPushButton(self.topoSubBtnFrame)
        self.topoBtn1.setObjectName(u"topoBtn1")
        self.topoBtn1.setMinimumSize(QSize(0, 50))
        self.topoBtn1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_14.addWidget(self.topoBtn1)

        self.topoBtn3 = QPushButton(self.topoSubBtnFrame)
        self.topoBtn3.setObjectName(u"topoBtn3")
        self.topoBtn3.setMinimumSize(QSize(0, 50))
        self.topoBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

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
        self.shaoeBtn1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_16.addWidget(self.shaoeBtn1)

        self.shapeBtn2 = QPushButton(self.shapeBtnFrame)
        self.shapeBtn2.setObjectName(u"shapeBtn2")
        self.shapeBtn2.setMinimumSize(QSize(0, 50))
        self.shapeBtn2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_16.addWidget(self.shapeBtn2)

        self.shapeBtn3 = QPushButton(self.shapeBtnFrame)
        self.shapeBtn3.setObjectName(u"shapeBtn3")
        self.shapeBtn3.setMinimumSize(QSize(0, 50))
        self.shapeBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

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
        self.fatBtn1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_19.addWidget(self.fatBtn1)

        self.fatBtn2 = QPushButton(self.fatigueBtnFrame)
        self.fatBtn2.setObjectName(u"fatBtn2")
        self.fatBtn2.setMinimumSize(QSize(0, 50))
        self.fatBtn2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_19.addWidget(self.fatBtn2)

        self.fatBtn3 = QPushButton(self.fatigueBtnFrame)
        self.fatBtn3.setObjectName(u"fatBtn3")
        self.fatBtn3.setMinimumSize(QSize(0, 50))
        self.fatBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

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
        self.verticalLayout_46 = QVBoxLayout(self.overlaysSubMenu)
        self.verticalLayout_46.setSpacing(0)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")
        self.verticalLayout_46.setContentsMargins(0, 0, 0, 0)
        self.simulationOverlaysExtMenuFrame1 = QFrame(self.overlaysSubMenu)
        self.simulationOverlaysExtMenuFrame1.setObjectName(u"simulationOverlaysExtMenuFrame1")
        self.simulationOverlaysExtMenuFrame1.setMinimumSize(QSize(0, 50))
        self.simulationOverlaysExtMenuFrame1.setMaximumSize(QSize(16777215, 50))
        self.simulationOverlaysExtMenuFrame1.setStyleSheet(u"background-color: rgb(120, 124, 140);")
        self.simulationOverlaysExtMenuFrame1.setFrameShape(QFrame.StyledPanel)
        self.simulationOverlaysExtMenuFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.simulationOverlaysExtMenuFrame1)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_14 = QLabel(self.simulationOverlaysExtMenuFrame1)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_16.addWidget(self.label_14)


        self.verticalLayout_46.addWidget(self.simulationOverlaysExtMenuFrame1)

        self.simulationOverlaysExtMenuFrame2 = QFrame(self.overlaysSubMenu)
        self.simulationOverlaysExtMenuFrame2.setObjectName(u"simulationOverlaysExtMenuFrame2")
        self.simulationOverlaysExtMenuFrame2.setFrameShape(QFrame.StyledPanel)
        self.simulationOverlaysExtMenuFrame2.setFrameShadow(QFrame.Raised)
        self.simOverBtnFrame = QFrame(self.simulationOverlaysExtMenuFrame2)
        self.simOverBtnFrame.setObjectName(u"simOverBtnFrame")
        self.simOverBtnFrame.setGeometry(QRect(0, 0, 200, 150))
        self.simOverBtnFrame.setMaximumSize(QSize(16777215, 150))
        self.simOverBtnFrame.setFrameShape(QFrame.StyledPanel)
        self.simOverBtnFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_66 = QVBoxLayout(self.simOverBtnFrame)
        self.verticalLayout_66.setSpacing(0)
        self.verticalLayout_66.setObjectName(u"verticalLayout_66")
        self.verticalLayout_66.setContentsMargins(0, 0, 0, 0)
        self.materialManagementMenuBtn = QPushButton(self.simOverBtnFrame)
        self.materialManagementMenuBtn.setObjectName(u"materialManagementMenuBtn")
        self.materialManagementMenuBtn.setMinimumSize(QSize(0, 50))
        self.materialManagementMenuBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_66.addWidget(self.materialManagementMenuBtn)

        self.fileTransformMenuBtn = QPushButton(self.simOverBtnFrame)
        self.fileTransformMenuBtn.setObjectName(u"fileTransformMenuBtn")
        self.fileTransformMenuBtn.setMinimumSize(QSize(0, 50))
        self.fileTransformMenuBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_66.addWidget(self.fileTransformMenuBtn)

        self.simBtn3 = QPushButton(self.simOverBtnFrame)
        self.simBtn3.setObjectName(u"simBtn3")
        self.simBtn3.setMinimumSize(QSize(0, 50))
        self.simBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_66.addWidget(self.simBtn3)

        self.frame_45 = QFrame(self.simulationOverlaysExtMenuFrame2)
        self.frame_45.setObjectName(u"frame_45")
        self.frame_45.setGeometry(QRect(0, 150, 200, 687))
        self.frame_45.setFrameShape(QFrame.StyledPanel)
        self.frame_45.setFrameShadow(QFrame.Raised)

        self.verticalLayout_46.addWidget(self.simulationOverlaysExtMenuFrame2)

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
        self.label_13 = QLabel(self.titleFrame)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"    color: #dcdcdc; /* ultra-light grey text */")
        self.label_13.setMargin(10)

        self.horizontalLayout_11.addWidget(self.label_13)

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
        self.contentMainFrame.setStyleSheet(u"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* Base frame: white background                                           */\n"
"#contentMainFrame {\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* QPushButton styling inside contentMainFrame                             */\n"
"#contentMainFrame QPushButton {\n"
"    background-position: center;\n"
"    background-repeat: no-repeat;\n"
"    border: 1px solid rgb(200, 200, 205);\n"
"    border-radius: 8px;\n"
"    background-color: rgb(230, 230, 235);\n"
"    color: rgb(50, 50, 55);\n"
"    padding: 6px 12px;\n"
"    text-align: center;\n"
"}\n"
"#contentMainFrame QPushButton:hover {\n"
"    background-color: rgb(210, 215, 220);\n"
"    color: rgb(30, 30, 35);\n"
"}\n"
"#contentMainFrame QPushButton:pressed {\n"
"    background-color: rgb(180, 185, 190);\n"
"    color: rgb(70, 70, 75);\n"
"}\n"
"#contentMainFrame QPushButton:checked {\n"
"    background-color: rgb(200, 205, 210);\n"
"    color: rgb(30, 30, 35);\n"
"}\n"
"#contentMainFrame QPushButton:disabled {\n"
"    background-color: #eeeeee;\n"
"    color: #777777;\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* Common text-color for labels, line-edits and combos inside the frame     */\n"
"#contentMainFrame QLabel,\n"
"#contentMainFrame QLineEdit,\n"
"#contentMainFrame QComboBox {\n"
"    color: rgb(50, 50, 55);       /* dark gray text */\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* QLineEdit styling                                                         */\n"
"#contentMainFrame QLineEdit {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 1px solid rgb(200, 200, 205);\n"
"    border-radius: 6px;\n"
"    padding: 4px 8px;\n"
"    selection-background-color: rgb(200, 210, 225);\n"
"    selection-color: rgb(10, 10, 10);\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* 1) Base combobox (the display area) \u2013 makes sure the shown text is dark */\n"
"#contentMainFrame QComboBox {\n"
""
                        "    background-color: rgb(245, 245, 250);\n"
"    border: 1px solid rgb(200, 200, 205);\n"
"    border-radius: 6px;\n"
"    padding: 4px 8px;\n"
"    \n"
"    color: rgb(50, 50, 55);       /* <\u2014 ensure display text is dark */\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* 2) Editable combo: keep the same background and force the inner QLineEdit */\n"
"#contentMainFrame QComboBox:editable {\n"
"    padding-right: 20px;          /* leave space for drop-down arrow */\n"
"}\n"
"#contentMainFrame QComboBox:editable QLineEdit {\n"
"    background: transparent;      /* show combo\u2019s b"
                        "g */\n"
"    color: rgb(50, 50, 55);       /* <\u2014 force chosen-file text to be dark */\n"
"    selection-background-color: rgb(200, 210, 225);\n"
"    selection-color: rgb(10, 10, 10);\n"
"}\n"
"/* style the placeholder (if you\u2019re using placeholderText=\"No file selected\u2026\") */\n"
"#contentMainFrame QComboBox:editable QLineEdit::placeholder {\n"
"    color: rgb(80, 80, 85);       /* make the \u201cNo file selected\u2026\u201d grey-dark */\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* 3) Drop-down arrow and container */\n"
"#contentMainFrame QComboBox::drop-down {\n"
"    "
                        "subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 20px;\n"
"    border-left: 1px solid rgb(200, 200, 205);\n"
"}\n"
"#contentMainFrame QComboBox::down-arrow {\n"
"    width: 8px;\n"
"    height: 8px;\n"
"    image: url(:/icons/chevron-down.svg);  /* your arrow icon */\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* 4) Popup list styling */\n"
"#contentMainFrame QComboBox QAbstractItemView {\n"
"    background-color: rgb(255, 255, 255);\n"
"    color: rgb(50, 50, 55);       /* make list-item text dark too */\n"
"    border: 1px solid rgb(200, 200, 205);\n"
""
                        "    border-radius: 6px;\n"
"    selection-background-color: rgb(210, 215, 220);\n"
"    selection-color: rgb(30, 30, 35);\n"
"}\n"
"#contentMainFrame QComboBox QAbstractItemView::item {\n"
"    padding: 4px 8px;\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* 5) Focus and disabled states */\n"
"#contentMainFrame QComboBox:focus {\n"
"    border: 1px solid rgb(100, 150, 200);\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"#contentMainFrame QComboBox:disabled {\n"
"    background-color: #f5f5f5;\n"
"    color: #999999;\n"
"}\n"
"\n"
"\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"   QTreeView Styling (scoped to contentMainFrame)\n"
"   \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"\n"
"/* 1) Base view: white background, no zebra stripes, black text */\n"
"#contentMainFrame QTreeView {\n"
"    background-color: rgb(255, 255, 255);           /* pure white */\n"
"    alternate-background-color: rgb(255, 255, 255); /* force white on alternating rows */\n"
"    color: rgb(0, 0, 0);                            /* text in black */\n"
"    selection-background-color: rgb(200, 220, 245); /* subtle blue-tint on select */\n"
"    selection-color: rgb(0, 0, 0);                  /* ke"
                        "ep selected text black */\n"
"    gridline-color: rgb(200, 200, 205);             /* light grid lines if used */\n"
"    icon-size: 24px 24px;                           /* larger icons help drive row height */\n"
"    outline: none;                                  /* remove focus rectangle */\n"
"    border: 1px solid rgb(200, 200, 205);           /* light grey border around view */\n"
"}\n"
"\n"
"/* 2) Items (rows): ensure taller rows and pure white bg */\n"
"#contentMainFrame QTreeView::item {\n"
"    background-color: rgb(255, 255, 255); /* force white row background */\n"
"    min-height: 20px;                     /* prevent rows from being too short */\n"
"    padding-top: 6px;\n"
"    padding-bottom: 6px;\n"
"    color: rgb(0, 0, 0);                  /* item text in black */\n"
"}\n"
"\n"
"/* 3) Hover state (optional feedback) */\n"
"#contentMainFrame QTreeView::item:hover {\n"
"    background-color: rgb(245, 245, 245); /* very light grey hover */\n"
"    color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"/* 4) Select"
                        "ed row override */\n"
"#contentMainFrame QTreeView::item:selected {\n"
"    background-color: rgb(200, 220, 245);\n"
"    color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"/* 5) Header sections: light grey background, black text */\n"
"#contentMainFrame QTreeView QHeaderView::section {\n"
"    background-color: rgb(230, 230, 235);\n"
"    padding: 4px;\n"
"    border: 1px solid rgb(200, 200, 205);\n"
"    border-left: none;\n"
"    border-top: none;\n"
"    font-weight: bold;\n"
"    color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"/* 6) Branch indicators: supply your own icons */\n"
"#contentMainFrame QTreeView::branch:has-children:!adjoins-item {\n"
"    border-image: none;\n"
"    image: url(:/icons/branch_closed.png);\n"
"}\n"
"#contentMainFrame QTreeView::branch:has-children:adjoins-item {\n"
"    border-image: none;\n"
"    image: url(:/icons/branch_open.png);\n"
"}\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500"
                        "\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\n"
"   Vertical Scrollbar Styling for QTreeView\n"
"   \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"\n"
"\n"
"\n"
"/* \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500 */\n"
"/* QTableWidget Styling                                          "
                        "            */\n"
"#contentMainFrame QTableWidget {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 1px solid rgb(200, 200, 205);\n"
"    gridline-color: rgb(220, 220, 225);\n"
"    color: rgb(0, 0, 0);\n"
"    selection-background-color: rgb(200, 220, 245);\n"
"    selection-color: rgb(0, 0, 0);\n"
"    alternate-background-color: rgb(248, 248, 250);\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"/* Headers */\n"
"#contentMainFrame QTableWidget QHeaderView::section {\n"
"    background-color: rgb(230, 230, 235);\n"
"    color: rgb(0, 0, 0);\n"
"    padding: 4px 6px;\n"
"    border: 1px solid rgb(200, 200, 205);\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"/* Cells */\n"
"#contentMainFrame QTableWidget::item {\n"
"    padding: 6px;\n"
"    border: none;  /* keep it clean, gridlines already visible */\n"
"}\n"
"\n"
"/* Hover on cells */\n"
"#contentMainFrame QTableWidget::item:hover {\n"
"    background-color: rgb(240, 245, 250);\n"
"    color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"/* Selected cells */\n"
"#contentM"
                        "ainFrame QTableWidget::item:selected {\n"
"    background-color: rgb(200, 220, 245);\n"
"    color: rgb(0, 0, 0);\n"
"}\n"
"\n"
"/* Focus indicator removal (optional) */\n"
"#contentMainFrame QTableWidget::item:focus {\n"
"    outline: none;\n"
"}\n"
"\n"
"\n"
"")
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
        self.visualizationTab = QWidget()
        self.visualizationTab.setObjectName(u"visualizationTab")
        self.verticalLayout_36 = QVBoxLayout(self.visualizationTab)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.verticalLayout_36.setContentsMargins(9, 9, 9, 9)
        self.visTabMainFrame = QFrame(self.visualizationTab)
        self.visTabMainFrame.setObjectName(u"visTabMainFrame")
        self.visTabMainFrame.setFrameShape(QFrame.StyledPanel)
        self.visTabMainFrame.setFrameShadow(QFrame.Raised)
        self.gridLayout_3 = QGridLayout(self.visTabMainFrame)
        self.gridLayout_3.setSpacing(3)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setContentsMargins(0, 0, 0, 0)
        self.mainDataExplorerFrame = QFrame(self.visTabMainFrame)
        self.mainDataExplorerFrame.setObjectName(u"mainDataExplorerFrame")
        self.mainDataExplorerFrame.setMaximumSize(QSize(260, 16777215))
        self.mainDataExplorerFrame.setStyleSheet(u"")
        self.mainDataExplorerFrame.setFrameShape(QFrame.StyledPanel)
        self.mainDataExplorerFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_37 = QVBoxLayout(self.mainDataExplorerFrame)
        self.verticalLayout_37.setSpacing(3)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.verticalLayout_37.setContentsMargins(0, 0, 0, 0)
        self.dataExplrorerFrame = QFrame(self.mainDataExplorerFrame)
        self.dataExplrorerFrame.setObjectName(u"dataExplrorerFrame")
        self.dataExplrorerFrame.setMaximumSize(QSize(16777215, 200))
        self.dataExplrorerFrame.setFrameShape(QFrame.StyledPanel)
        self.dataExplrorerFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_38 = QVBoxLayout(self.dataExplrorerFrame)
        self.verticalLayout_38.setSpacing(0)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.verticalLayout_38.setContentsMargins(0, 0, 0, 0)
        self.frame_16 = QFrame(self.dataExplrorerFrame)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setMaximumSize(QSize(16777214, 16777215))
        self.frame_16.setFrameShape(QFrame.StyledPanel)
        self.frame_16.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_16)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.treeWidget = QTreeWidget(self.frame_16)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setText(0, u"1");
        self.treeWidget.setHeaderItem(__qtreewidgetitem)
        self.treeWidget.setObjectName(u"treeWidget")

        self.horizontalLayout_19.addWidget(self.treeWidget)


        self.verticalLayout_38.addWidget(self.frame_16)

        self.btnVisFrame = QFrame(self.dataExplrorerFrame)
        self.btnVisFrame.setObjectName(u"btnVisFrame")
        self.btnVisFrame.setMinimumSize(QSize(0, 50))
        self.btnVisFrame.setMaximumSize(QSize(16777215, 50))
        self.btnVisFrame.setFrameShape(QFrame.StyledPanel)
        self.btnVisFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.btnVisFrame)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.addModel = QPushButton(self.btnVisFrame)
        self.addModel.setObjectName(u"addModel")
        self.addModel.setMaximumSize(QSize(40, 40))
        self.addModel.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.addModel.setStyleSheet(u"background-image: url(:/icon/images/logo/ChatGPT Image 29. Aug. 2025, 12_06_17.png);")

        self.horizontalLayout_20.addWidget(self.addModel)

        self.addResults = QPushButton(self.btnVisFrame)
        self.addResults.setObjectName(u"addResults")
        self.addResults.setMaximumSize(QSize(40, 40))
        self.addResults.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.addResults.setStyleSheet(u"background-image: url(:/icon/images/logo/Symbolische Dateiverwaltung-Icons.png);")

        self.horizontalLayout_20.addWidget(self.addResults)

        self.showResult = QPushButton(self.btnVisFrame)
        self.showResult.setObjectName(u"showResult")
        self.showResult.setMaximumSize(QSize(40, 40))
        self.showResult.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.showResult.setStyleSheet(u"background-image: url(:/icon/images/logo/Minimalist Schwarzes Auge Symbol.png);")

        self.horizontalLayout_20.addWidget(self.showResult)

        self.deleteItems = QPushButton(self.btnVisFrame)
        self.deleteItems.setObjectName(u"deleteItems")
        self.deleteItems.setMaximumSize(QSize(40, 40))
        self.deleteItems.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.deleteItems.setStyleSheet(u"background-image: url(:/icon/images/logo/ChatGPT Image 29. Aug. 2025, 13_35_07.png);")

        self.horizontalLayout_20.addWidget(self.deleteItems)

        self.exportModel = QPushButton(self.btnVisFrame)
        self.exportModel.setObjectName(u"exportModel")
        self.exportModel.setMaximumSize(QSize(40, 40))
        self.exportModel.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.exportModel.setStyleSheet(u"background-image: url(:/icon/images/logo/diskette.png);")

        self.horizontalLayout_20.addWidget(self.exportModel)


        self.verticalLayout_38.addWidget(self.btnVisFrame)


        self.verticalLayout_37.addWidget(self.dataExplrorerFrame)

        self.controlPanelFrame = QFrame(self.mainDataExplorerFrame)
        self.controlPanelFrame.setObjectName(u"controlPanelFrame")
        self.controlPanelFrame.setMinimumSize(QSize(0, 100))
        self.controlPanelFrame.setMaximumSize(QSize(16777215, 16777215))
        self.controlPanelFrame.setStyleSheet(u"")
        self.controlPanelFrame.setFrameShape(QFrame.StyledPanel)
        self.controlPanelFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_40 = QVBoxLayout(self.controlPanelFrame)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.verticalLayout_40.setContentsMargins(0, 0, 0, 0)
        self.displayOptionGB = QGroupBox(self.controlPanelFrame)
        self.displayOptionGB.setObjectName(u"displayOptionGB")
        self.displayOptionGB.setMinimumSize(QSize(0, 240))
        self.displayOptionGB.setMaximumSize(QSize(16777215, 280))
        self.verticalLayout_44 = QVBoxLayout(self.displayOptionGB)
        self.verticalLayout_44.setSpacing(0)
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.verticalLayout_44.setContentsMargins(0, 0, 0, 0)
        self.frame_18 = QFrame(self.displayOptionGB)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setFrameShape(QFrame.StyledPanel)
        self.frame_18.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_27 = QHBoxLayout(self.frame_18)
        self.horizontalLayout_27.setSpacing(0)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(5, 0, 0, 0)
        self.wireFrameRBtn = QRadioButton(self.frame_18)
        self.wireFrameRBtn.setObjectName(u"wireFrameRBtn")
        self.wireFrameRBtn.setMinimumSize(QSize(90, 0))

        self.horizontalLayout_27.addWidget(self.wireFrameRBtn)

        self.solidRadioBtn = QRadioButton(self.frame_18)
        self.solidRadioBtn.setObjectName(u"solidRadioBtn")
        self.solidRadioBtn.setMinimumSize(QSize(50, 0))
        self.solidRadioBtn.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_27.addWidget(self.solidRadioBtn)

        self.showMeshCheckBox = QCheckBox(self.frame_18)
        self.showMeshCheckBox.setObjectName(u"showMeshCheckBox")
        self.showMeshCheckBox.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_27.addWidget(self.showMeshCheckBox)


        self.verticalLayout_44.addWidget(self.frame_18)

        self.frame_19 = QFrame(self.displayOptionGB)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setFrameShape(QFrame.StyledPanel)
        self.frame_19.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_30 = QHBoxLayout(self.frame_19)
        self.horizontalLayout_30.setSpacing(0)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(1, 0, 0, 0)
        self.xyView = QPushButton(self.frame_19)
        self.xyView.setObjectName(u"xyView")
        self.xyView.setMinimumSize(QSize(33, 33))
        self.xyView.setMaximumSize(QSize(33, 33))
        self.xyView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.xyView.setStyleSheet(u"background-image: url(:/icon/images/logo/XY.png);")

        self.horizontalLayout_30.addWidget(self.xyView)

        self.yxView = QPushButton(self.frame_19)
        self.yxView.setObjectName(u"yxView")
        self.yxView.setMinimumSize(QSize(33, 33))
        self.yxView.setMaximumSize(QSize(33, 33))
        self.yxView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.yxView.setStyleSheet(u"background-image: url(:/icon/images/logo/YX.png);")

        self.horizontalLayout_30.addWidget(self.yxView)

        self.xzView = QPushButton(self.frame_19)
        self.xzView.setObjectName(u"xzView")
        self.xzView.setMinimumSize(QSize(33, 33))
        self.xzView.setMaximumSize(QSize(33, 33))
        self.xzView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.xzView.setStyleSheet(u"background-image: url(:/icon/images/logo/XZ.png);")

        self.horizontalLayout_30.addWidget(self.xzView)

        self.zxView = QPushButton(self.frame_19)
        self.zxView.setObjectName(u"zxView")
        self.zxView.setMinimumSize(QSize(33, 33))
        self.zxView.setMaximumSize(QSize(33, 33))
        self.zxView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.zxView.setStyleSheet(u"background-image: url(:/icon/images/logo/ZX.png);")

        self.horizontalLayout_30.addWidget(self.zxView)

        self.yzView = QPushButton(self.frame_19)
        self.yzView.setObjectName(u"yzView")
        self.yzView.setMinimumSize(QSize(33, 33))
        self.yzView.setMaximumSize(QSize(33, 33))
        self.yzView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.yzView.setStyleSheet(u"background-image: url(:/icon/images/logo/YZ.png);")

        self.horizontalLayout_30.addWidget(self.yzView)

        self.zyView = QPushButton(self.frame_19)
        self.zyView.setObjectName(u"zyView")
        self.zyView.setMinimumSize(QSize(33, 33))
        self.zyView.setMaximumSize(QSize(33, 33))
        self.zyView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.zyView.setStyleSheet(u"background-image: url(:/icon/images/logo/ZY.png);")

        self.horizontalLayout_30.addWidget(self.zyView)

        self.xyzView = QPushButton(self.frame_19)
        self.xyzView.setObjectName(u"xyzView")
        self.xyzView.setMinimumSize(QSize(33, 33))
        self.xyzView.setMaximumSize(QSize(33, 33))
        self.xyzView.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.xyzView.setStyleSheet(u"background-image: url(:/icon/images/logo/XYZ.png);")

        self.horizontalLayout_30.addWidget(self.xyzView)


        self.verticalLayout_44.addWidget(self.frame_19)

        self.frame_31 = QFrame(self.displayOptionGB)
        self.frame_31.setObjectName(u"frame_31")
        self.frame_31.setFrameShape(QFrame.StyledPanel)
        self.frame_31.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_41 = QHBoxLayout(self.frame_31)
        self.horizontalLayout_41.setSpacing(5)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.horizontalLayout_41.setContentsMargins(5, 5, 5, 5)
        self.label_19 = QLabel(self.frame_31)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setMinimumSize(QSize(95, 0))

        self.horizontalLayout_41.addWidget(self.label_19)

        self.selectionComboBox = QComboBox(self.frame_31)
        self.selectionComboBox.addItem("")
        self.selectionComboBox.addItem("")
        self.selectionComboBox.addItem("")
        self.selectionComboBox.addItem("")
        self.selectionComboBox.addItem("")
        self.selectionComboBox.setObjectName(u"selectionComboBox")
        self.selectionComboBox.setMinimumSize(QSize(150, 0))
        self.selectionComboBox.setMaximumSize(QSize(16777215, 25))

        self.horizontalLayout_41.addWidget(self.selectionComboBox)


        self.verticalLayout_44.addWidget(self.frame_31)

        self.frame_27 = QFrame(self.displayOptionGB)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setFrameShape(QFrame.StyledPanel)
        self.frame_27.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_28 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_28.setSpacing(4)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(5, 0, 0, 0)
        self.xAxisCrossRbtn = QRadioButton(self.frame_27)
        self.xAxisCrossRbtn.setObjectName(u"xAxisCrossRbtn")
        self.xAxisCrossRbtn.setMinimumSize(QSize(50, 0))

        self.horizontalLayout_28.addWidget(self.xAxisCrossRbtn)

        self.yAxisCrossRbtn = QRadioButton(self.frame_27)
        self.yAxisCrossRbtn.setObjectName(u"yAxisCrossRbtn")
        self.yAxisCrossRbtn.setMinimumSize(QSize(50, 0))

        self.horizontalLayout_28.addWidget(self.yAxisCrossRbtn)

        self.radioButton_2 = QRadioButton(self.frame_27)
        self.radioButton_2.setObjectName(u"radioButton_2")
        self.radioButton_2.setMinimumSize(QSize(50, 0))

        self.horizontalLayout_28.addWidget(self.radioButton_2)

        self.noneAxisCrossRbtn = QRadioButton(self.frame_27)
        self.noneAxisCrossRbtn.setObjectName(u"noneAxisCrossRbtn")
        self.noneAxisCrossRbtn.setMinimumSize(QSize(50, 0))

        self.horizontalLayout_28.addWidget(self.noneAxisCrossRbtn)


        self.verticalLayout_44.addWidget(self.frame_27)

        self.crossScrollFrame = QFrame(self.displayOptionGB)
        self.crossScrollFrame.setObjectName(u"crossScrollFrame")
        self.crossScrollFrame.setFrameShape(QFrame.StyledPanel)
        self.crossScrollFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_31 = QHBoxLayout(self.crossScrollFrame)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalScrollBar = QScrollBar(self.crossScrollFrame)
        self.horizontalScrollBar.setObjectName(u"horizontalScrollBar")
        self.horizontalScrollBar.setOrientation(Qt.Horizontal)

        self.horizontalLayout_31.addWidget(self.horizontalScrollBar)


        self.verticalLayout_44.addWidget(self.crossScrollFrame)


        self.verticalLayout_40.addWidget(self.displayOptionGB)

        self.resultVisulaizationGB = QGroupBox(self.controlPanelFrame)
        self.resultVisulaizationGB.setObjectName(u"resultVisulaizationGB")
        self.resultVisulaizationGB.setMinimumSize(QSize(0, 300))
        self.resultVisulaizationGB.setStyleSheet(u"")
        self.verticalLayout_41 = QVBoxLayout(self.resultVisulaizationGB)
        self.verticalLayout_41.setSpacing(0)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.verticalLayout_41.setContentsMargins(0, 3, 0, 0)
        self.frame_17 = QFrame(self.resultVisulaizationGB)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setMinimumSize(QSize(0, 50))
        self.frame_17.setMaximumSize(QSize(546456, 70))
        self.frame_17.setFrameShape(QFrame.StyledPanel)
        self.frame_17.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_52 = QHBoxLayout(self.frame_17)
        self.horizontalLayout_52.setSpacing(5)
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.horizontalLayout_52.setContentsMargins(5, 5, 5, 0)
        self.label_17 = QLabel(self.frame_17)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_52.addWidget(self.label_17)

        self.colorMapsCombo = QComboBox(self.frame_17)
        self.colorMapsCombo.setObjectName(u"colorMapsCombo")
        self.colorMapsCombo.setMinimumSize(QSize(150, 0))
        self.colorMapsCombo.setMaximumSize(QSize(16777215, 25))

        self.horizontalLayout_52.addWidget(self.colorMapsCombo)


        self.verticalLayout_41.addWidget(self.frame_17)

        self.frame_28 = QFrame(self.resultVisulaizationGB)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setMinimumSize(QSize(0, 60))
        self.frame_28.setMaximumSize(QSize(16777215, 70))
        self.frame_28.setFrameShape(QFrame.StyledPanel)
        self.frame_28.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_17 = QHBoxLayout(self.frame_28)
        self.horizontalLayout_17.setSpacing(0)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.frame_46 = QFrame(self.frame_28)
        self.frame_46.setObjectName(u"frame_46")
        self.frame_46.setMinimumSize(QSize(60, 0))
        self.frame_46.setMaximumSize(QSize(100, 16777215))
        self.frame_46.setFrameShape(QFrame.StyledPanel)
        self.frame_46.setFrameShadow(QFrame.Raised)
        self.verticalLayout_53 = QVBoxLayout(self.frame_46)
        self.verticalLayout_53.setSpacing(0)
        self.verticalLayout_53.setObjectName(u"verticalLayout_53")
        self.verticalLayout_53.setContentsMargins(5, 0, 0, 0)
        self.label_20 = QLabel(self.frame_46)
        self.label_20.setObjectName(u"label_20")

        self.verticalLayout_53.addWidget(self.label_20)

        self.label_21 = QLabel(self.frame_46)
        self.label_21.setObjectName(u"label_21")

        self.verticalLayout_53.addWidget(self.label_21)


        self.horizontalLayout_17.addWidget(self.frame_46)

        self.frame_30 = QFrame(self.frame_28)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setMinimumSize(QSize(40, 0))
        self.frame_30.setMaximumSize(QSize(40, 16777215))
        self.frame_30.setFrameShape(QFrame.StyledPanel)
        self.frame_30.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_53 = QHBoxLayout(self.frame_30)
        self.horizontalLayout_53.setSpacing(0)
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.horizontalLayout_53.setContentsMargins(0, 0, 0, 0)
        self.autoRangeBtn = QPushButton(self.frame_30)
        self.autoRangeBtn.setObjectName(u"autoRangeBtn")
        self.autoRangeBtn.setMinimumSize(QSize(33, 33))
        self.autoRangeBtn.setMaximumSize(QSize(33, 33))
        self.autoRangeBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/Auto.png);")

        self.horizontalLayout_53.addWidget(self.autoRangeBtn)


        self.horizontalLayout_17.addWidget(self.frame_30)

        self.frame_44 = QFrame(self.frame_28)
        self.frame_44.setObjectName(u"frame_44")
        self.frame_44.setMinimumSize(QSize(90, 0))
        self.frame_44.setFrameShape(QFrame.StyledPanel)
        self.frame_44.setFrameShadow(QFrame.Raised)
        self.verticalLayout_54 = QVBoxLayout(self.frame_44)
        self.verticalLayout_54.setSpacing(0)
        self.verticalLayout_54.setObjectName(u"verticalLayout_54")
        self.verticalLayout_54.setContentsMargins(5, 0, 5, 0)
        self.limitRangeMin = QDoubleSpinBox(self.frame_44)
        self.limitRangeMin.setObjectName(u"limitRangeMin")
        self.limitRangeMin.setDecimals(3)
        self.limitRangeMin.setMinimum(-10000000000000000000.000000000000000)
        self.limitRangeMin.setMaximum(10000000000000000.000000000000000)

        self.verticalLayout_54.addWidget(self.limitRangeMin)

        self.limitRangeMax = QDoubleSpinBox(self.frame_44)
        self.limitRangeMax.setObjectName(u"limitRangeMax")
        self.limitRangeMax.setDecimals(3)
        self.limitRangeMax.setMinimum(-9999999999999.000000000000000)
        self.limitRangeMax.setMaximum(99999999999999.000000000000000)

        self.verticalLayout_54.addWidget(self.limitRangeMax)


        self.horizontalLayout_17.addWidget(self.frame_44)


        self.verticalLayout_41.addWidget(self.frame_28)

        self.frame_32 = QFrame(self.resultVisulaizationGB)
        self.frame_32.setObjectName(u"frame_32")
        self.frame_32.setMinimumSize(QSize(0, 200))
        self.frame_32.setFrameShape(QFrame.StyledPanel)
        self.frame_32.setFrameShadow(QFrame.Raised)
        self.gridLayout_4 = QGridLayout(self.frame_32)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.gridLayout_4.setContentsMargins(5, 0, 5, 5)
        self.label_28 = QLabel(self.frame_32)
        self.label_28.setObjectName(u"label_28")

        self.gridLayout_4.addWidget(self.label_28, 2, 0, 1, 1)

        self.filterRangeHigh = QDoubleSpinBox(self.frame_32)
        self.filterRangeHigh.setObjectName(u"filterRangeHigh")
        self.filterRangeHigh.setDecimals(3)
        self.filterRangeHigh.setMinimum(-99999999999999.000000000000000)
        self.filterRangeHigh.setMaximum(99999999999999.000000000000000)
        self.filterRangeHigh.setValue(0.000000000000000)

        self.gridLayout_4.addWidget(self.filterRangeHigh, 2, 1, 1, 1)

        self.criteria1Combo = QComboBox(self.frame_32)
        self.criteria1Combo.setObjectName(u"criteria1Combo")
        self.criteria1Combo.setMaximumSize(QSize(16777215, 25))

        self.gridLayout_4.addWidget(self.criteria1Combo, 3, 1, 1, 1)

        self.label_29 = QLabel(self.frame_32)
        self.label_29.setObjectName(u"label_29")

        self.gridLayout_4.addWidget(self.label_29, 3, 0, 1, 1)

        self.label_31 = QLabel(self.frame_32)
        self.label_31.setObjectName(u"label_31")

        self.gridLayout_4.addWidget(self.label_31, 4, 0, 1, 1)

        self.filterRangeLow = QDoubleSpinBox(self.frame_32)
        self.filterRangeLow.setObjectName(u"filterRangeLow")
        self.filterRangeLow.setDecimals(3)
        self.filterRangeLow.setMinimum(-99999999999999.000000000000000)
        self.filterRangeLow.setMaximum(9999999999999.000000000000000)

        self.gridLayout_4.addWidget(self.filterRangeLow, 1, 1, 1, 1)

        self.label_27 = QLabel(self.frame_32)
        self.label_27.setObjectName(u"label_27")

        self.gridLayout_4.addWidget(self.label_27, 1, 0, 1, 1)

        self.filterModeCombo = QComboBox(self.frame_32)
        self.filterModeCombo.addItem("")
        self.filterModeCombo.addItem("")
        self.filterModeCombo.addItem("")
        self.filterModeCombo.addItem("")
        self.filterModeCombo.setObjectName(u"filterModeCombo")
        self.filterModeCombo.setMaximumSize(QSize(16777215, 25))

        self.gridLayout_4.addWidget(self.filterModeCombo, 0, 1, 1, 1)

        self.criteria2Combo = QComboBox(self.frame_32)
        self.criteria2Combo.setObjectName(u"criteria2Combo")
        self.criteria2Combo.setMaximumSize(QSize(16777215, 25))

        self.gridLayout_4.addWidget(self.criteria2Combo, 4, 1, 1, 1)

        self.label_22 = QLabel(self.frame_32)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMinimumSize(QSize(95, 0))
        self.label_22.setMaximumSize(QSize(115, 16777215))

        self.gridLayout_4.addWidget(self.label_22, 0, 0, 1, 1)

        self.label_26 = QLabel(self.frame_32)
        self.label_26.setObjectName(u"label_26")

        self.gridLayout_4.addWidget(self.label_26, 5, 0, 1, 1)

        self.safetyFactorSpin = QDoubleSpinBox(self.frame_32)
        self.safetyFactorSpin.setObjectName(u"safetyFactorSpin")
        self.safetyFactorSpin.setMinimum(-999999999999.000000000000000)
        self.safetyFactorSpin.setMaximum(99999999999.000000000000000)
        self.safetyFactorSpin.setSingleStep(0.500000000000000)

        self.gridLayout_4.addWidget(self.safetyFactorSpin, 5, 1, 1, 1)


        self.verticalLayout_41.addWidget(self.frame_32)

        self.frame_29 = QFrame(self.resultVisulaizationGB)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setMaximumSize(QSize(16777215, 70))
        self.frame_29.setFrameShape(QFrame.StyledPanel)
        self.frame_29.setFrameShadow(QFrame.Raised)
        self.gridLayout_2 = QGridLayout(self.frame_29)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setHorizontalSpacing(0)
        self.gridLayout_2.setVerticalSpacing(5)
        self.gridLayout_2.setContentsMargins(5, 0, 0, 0)
        self.showColotBarCheck = QCheckBox(self.frame_29)
        self.showColotBarCheck.setObjectName(u"showColotBarCheck")
        font1 = QFont()
        font1.setFamilies([u"Segoe UI"])
        font1.setPointSize(10)
        font1.setBold(False)
        font1.setItalic(False)
        font1.setUnderline(False)
        font1.setStrikeOut(False)
        self.showColotBarCheck.setFont(font1)
        self.showColotBarCheck.setChecked(True)

        self.gridLayout_2.addWidget(self.showColotBarCheck, 0, 1, 1, 1)

        self.showThresholdCheck = QCheckBox(self.frame_29)
        self.showThresholdCheck.setObjectName(u"showThresholdCheck")
        self.showThresholdCheck.setFont(font)

        self.gridLayout_2.addWidget(self.showThresholdCheck, 0, 2, 1, 1)


        self.verticalLayout_41.addWidget(self.frame_29)


        self.verticalLayout_40.addWidget(self.resultVisulaizationGB)


        self.verticalLayout_37.addWidget(self.controlPanelFrame)


        self.gridLayout_3.addWidget(self.mainDataExplorerFrame, 0, 0, 2, 1)

        self.splittedViewFrame = QFrame(self.visTabMainFrame)
        self.splittedViewFrame.setObjectName(u"splittedViewFrame")
        self.splittedViewFrame.setFrameShape(QFrame.StyledPanel)
        self.splittedViewFrame.setFrameShadow(QFrame.Raised)

        self.gridLayout_3.addWidget(self.splittedViewFrame, 0, 1, 1, 1)

        self.informationGB = QGroupBox(self.visTabMainFrame)
        self.informationGB.setObjectName(u"informationGB")
        self.informationGB.setMinimumSize(QSize(0, 100))
        self.informationGB.setMaximumSize(QSize(16777215, 100))
        self.verticalLayout_45 = QVBoxLayout(self.informationGB)
        self.verticalLayout_45.setSpacing(0)
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.verticalLayout_45.setContentsMargins(3, 9, 0, 0)
        self.infoTableView = QTableView(self.informationGB)
        self.infoTableView.setObjectName(u"infoTableView")

        self.verticalLayout_45.addWidget(self.infoTableView)


        self.gridLayout_3.addWidget(self.informationGB, 1, 1, 1, 1)


        self.verticalLayout_36.addWidget(self.visTabMainFrame)

        self.stackedWidget_2.addWidget(self.visualizationTab)
        self.topologyPlot = QWidget()
        self.topologyPlot.setObjectName(u"topologyPlot")
        self.topologyPlot.setStyleSheet(u"")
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
        self.horizontalLayout_14.setContentsMargins(5, 5, 5, 5)
        self.topoPlotToolView = QFrame(self.topologyView)
        self.topoPlotToolView.setObjectName(u"topoPlotToolView")
        self.topoPlotToolView.setMinimumSize(QSize(260, 0))
        self.topoPlotToolView.setMaximumSize(QSize(250, 16777215))
        self.topoPlotToolView.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_31 = QVBoxLayout(self.topoPlotToolView)
        self.verticalLayout_31.setSpacing(5)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.verticalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.topoPlotToolView1_2 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView1_2.setObjectName(u"topoPlotToolView1_2")
        self.topoPlotToolView1_2.setMaximumSize(QSize(16777215, 50))
        self.topoPlotToolView1_2.setFrameShape(QFrame.NoFrame)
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
        self.topoPlotImportFile.setStyleSheet(u"")

        self.verticalLayout_32.addWidget(self.topoPlotImportFile)


        self.verticalLayout_31.addWidget(self.topoPlotToolView1_2)

        self.topoPlotToolView2_2 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView2_2.setObjectName(u"topoPlotToolView2_2")
        self.topoPlotToolView2_2.setMinimumSize(QSize(0, 250))
        self.topoPlotToolView2_2.setMaximumSize(QSize(16777215, 250))
        self.topoPlotToolView2_2.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_33 = QVBoxLayout(self.topoPlotToolView2_2)
        self.verticalLayout_33.setSpacing(0)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.verticalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.TopoPlotTreeView = QTreeWidget(self.topoPlotToolView2_2)
        __qtreewidgetitem1 = QTreeWidgetItem()
        __qtreewidgetitem1.setText(0, u"File Management");
        self.TopoPlotTreeView.setHeaderItem(__qtreewidgetitem1)
        self.TopoPlotTreeView.setObjectName(u"TopoPlotTreeView")
        self.TopoPlotTreeView.setStyleSheet(u"")
        self.TopoPlotTreeView.setFrameShape(QFrame.StyledPanel)

        self.verticalLayout_33.addWidget(self.TopoPlotTreeView)


        self.verticalLayout_31.addWidget(self.topoPlotToolView2_2)

        self.frame_14 = QFrame(self.topoPlotToolView)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setMinimumSize(QSize(0, 100))
        self.frame_14.setMaximumSize(QSize(16777215, 100))
        self.frame_14.setFrameShape(QFrame.NoFrame)
        self.gridLayout = QGridLayout(self.frame_14)
        self.gridLayout.setSpacing(5)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.topoPlotselectnone = QPushButton(self.frame_14)
        self.topoPlotselectnone.setObjectName(u"topoPlotselectnone")
        self.topoPlotselectnone.setMaximumSize(QSize(125, 50))
        self.topoPlotselectnone.setStyleSheet(u"")

        self.gridLayout.addWidget(self.topoPlotselectnone, 0, 0, 1, 1)

        self.topoPlotRemoveEntry = QPushButton(self.frame_14)
        self.topoPlotRemoveEntry.setObjectName(u"topoPlotRemoveEntry")
        self.topoPlotRemoveEntry.setMaximumSize(QSize(125, 50))
        self.topoPlotRemoveEntry.setStyleSheet(u"")

        self.gridLayout.addWidget(self.topoPlotRemoveEntry, 3, 0, 1, 1)

        self.topoPlotExport = QPushButton(self.frame_14)
        self.topoPlotExport.setObjectName(u"topoPlotExport")
        self.topoPlotExport.setMinimumSize(QSize(0, 0))
        self.topoPlotExport.setMaximumSize(QSize(4536456, 50))
        self.topoPlotExport.setStyleSheet(u"")

        self.gridLayout.addWidget(self.topoPlotExport, 3, 2, 1, 1)

        self.topoPlotselectall = QPushButton(self.frame_14)
        self.topoPlotselectall.setObjectName(u"topoPlotselectall")
        self.topoPlotselectall.setMinimumSize(QSize(0, 0))
        self.topoPlotselectall.setMaximumSize(QSize(456456, 50))
        self.topoPlotselectall.setStyleSheet(u"")

        self.gridLayout.addWidget(self.topoPlotselectall, 0, 2, 1, 1)


        self.verticalLayout_31.addWidget(self.frame_14)

        self.topoPlotToolView3 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView3.setObjectName(u"topoPlotToolView3")
        self.topoPlotToolView3.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_34 = QVBoxLayout(self.topoPlotToolView3)
        self.verticalLayout_34.setSpacing(0)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.verticalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.frame_15 = QFrame(self.topoPlotToolView3)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_59 = QVBoxLayout(self.frame_15)
        self.verticalLayout_59.setObjectName(u"verticalLayout_59")
        self.label_12 = QLabel(self.frame_15)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"")

        self.verticalLayout_59.addWidget(self.label_12)

        self.topoFileComboBox = QComboBox(self.frame_15)
        self.topoFileComboBox.setObjectName(u"topoFileComboBox")
        self.topoFileComboBox.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout_59.addWidget(self.topoFileComboBox)


        self.verticalLayout_34.addWidget(self.frame_15)

        self.frame_11 = QFrame(self.topoPlotToolView3)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_60 = QVBoxLayout(self.frame_11)
        self.verticalLayout_60.setObjectName(u"verticalLayout_60")
        self.label_9 = QLabel(self.frame_11)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"")

        self.verticalLayout_60.addWidget(self.label_9)

        self.topoXComboBox = QComboBox(self.frame_11)
        self.topoXComboBox.setObjectName(u"topoXComboBox")
        self.topoXComboBox.setStyleSheet(u"\n"
"color: rgb(0, 0, 0);")

        self.verticalLayout_60.addWidget(self.topoXComboBox)


        self.verticalLayout_34.addWidget(self.frame_11)

        self.frame_12 = QFrame(self.topoPlotToolView3)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_61 = QVBoxLayout(self.frame_12)
        self.verticalLayout_61.setObjectName(u"verticalLayout_61")
        self.label_10 = QLabel(self.frame_12)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"")

        self.verticalLayout_61.addWidget(self.label_10)

        self.topoYComboBox = QComboBox(self.frame_12)
        self.topoYComboBox.setObjectName(u"topoYComboBox")
        self.topoYComboBox.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout_61.addWidget(self.topoYComboBox)


        self.verticalLayout_34.addWidget(self.frame_12)

        self.frame_13 = QFrame(self.topoPlotToolView3)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_62 = QVBoxLayout(self.frame_13)
        self.verticalLayout_62.setObjectName(u"verticalLayout_62")
        self.label_11 = QLabel(self.frame_13)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"")

        self.verticalLayout_62.addWidget(self.label_11)

        self.topoZComboBox = QComboBox(self.frame_13)
        self.topoZComboBox.setObjectName(u"topoZComboBox")
        self.topoZComboBox.setStyleSheet(u"color: rgb(0, 0, 0);")

        self.verticalLayout_62.addWidget(self.topoZComboBox)


        self.verticalLayout_34.addWidget(self.frame_13)


        self.verticalLayout_31.addWidget(self.topoPlotToolView3)

        self.topoPlotToolView4 = QFrame(self.topoPlotToolView)
        self.topoPlotToolView4.setObjectName(u"topoPlotToolView4")
        self.topoPlotToolView4.setMaximumSize(QSize(16777215, 50))
        self.topoPlotToolView4.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_35 = QVBoxLayout(self.topoPlotToolView4)
        self.verticalLayout_35.setSpacing(0)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.verticalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.pushButton_2 = QPushButton(self.topoPlotToolView4)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(0, 50))
        self.pushButton_2.setStyleSheet(u"")

        self.verticalLayout_35.addWidget(self.pushButton_2)


        self.verticalLayout_31.addWidget(self.topoPlotToolView4)


        self.horizontalLayout_14.addWidget(self.topoPlotToolView)

        self.topoPlotPlotView = QFrame(self.topologyView)
        self.topoPlotPlotView.setObjectName(u"topoPlotPlotView")
        self.topoPlotPlotView.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_30 = QVBoxLayout(self.topoPlotPlotView)
        self.verticalLayout_30.setSpacing(0)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalLayout_30.setContentsMargins(9, 9, 9, 9)
        self.stackedWidget_3 = QStackedWidget(self.topoPlotPlotView)
        self.stackedWidget_3.setObjectName(u"stackedWidget_3")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.verticalLayout_51 = QVBoxLayout(self.page)
        self.verticalLayout_51.setSpacing(0)
        self.verticalLayout_51.setObjectName(u"verticalLayout_51")
        self.verticalLayout_51.setContentsMargins(0, 0, 0, 0)
        self.frame_52 = QFrame(self.page)
        self.frame_52.setObjectName(u"frame_52")
        self.frame_52.setMouseTracking(False)
        self.frame_52.setStyleSheet(u"color: black;")
        self.frame_52.setFrameShape(QFrame.NoFrame)
        self.verticalLayout_63 = QVBoxLayout(self.frame_52)
        self.verticalLayout_63.setSpacing(0)
        self.verticalLayout_63.setObjectName(u"verticalLayout_63")
        self.verticalLayout_63.setContentsMargins(0, 0, 0, 0)
        self.frame_53 = QFrame(self.frame_52)
        self.frame_53.setObjectName(u"frame_53")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.frame_53.sizePolicy().hasHeightForWidth())
        self.frame_53.setSizePolicy(sizePolicy3)
        self.frame_53.setFrameShape(QFrame.NoFrame)

        self.verticalLayout_63.addWidget(self.frame_53)

        self.label_18 = QLabel(self.frame_52)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setLayoutDirection(Qt.LeftToRight)
        self.label_18.setStyleSheet(u"font: 9pt \"Segoe MDL2 Assets\";")
        self.label_18.setAlignment(Qt.AlignCenter)

        self.verticalLayout_63.addWidget(self.label_18)


        self.verticalLayout_51.addWidget(self.frame_52)

        self.stackedWidget_3.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.stackedWidget_3.addWidget(self.page_2)

        self.verticalLayout_30.addWidget(self.stackedWidget_3)


        self.horizontalLayout_14.addWidget(self.topoPlotPlotView)


        self.horizontalLayout_12.addWidget(self.topologyView)

        self.stackedWidget_2.addWidget(self.topologyPlot)
        self.CO2EmissionCastingPage = QWidget()
        self.CO2EmissionCastingPage.setObjectName(u"CO2EmissionCastingPage")
        self.CO2EmissionCastingPage.setStyleSheet(u"QToolTip {\n"
"    background-color: #ffffe0;        /* Light yellow background */\n"
"    background-image: none;           /* \ud83d\udeab Ensure no background image is shown */\n"
"    color: black;                     /* Tooltip text color */\n"
"    border: 1px solid #666666;        /* Dark border for contrast */\n"
"    padding: 6px;                     /* Internal spacing */\n"
"    font: 10pt \"Segoe UI\";            /* Font style */\n"
"    border-radius: 4px;               /* Rounded corners */\n"
"}")
        self.horizontalLayout_39 = QHBoxLayout(self.CO2EmissionCastingPage)
        self.horizontalLayout_39.setSpacing(0)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(9, 9, 9, 9)
        self.frame_50 = QFrame(self.CO2EmissionCastingPage)
        self.frame_50.setObjectName(u"frame_50")
        self.frame_50.setMinimumSize(QSize(550, 0))
        self.frame_50.setFrameShape(QFrame.StyledPanel)
        self.frame_50.setFrameShadow(QFrame.Raised)
        self.verticalLayout_47 = QVBoxLayout(self.frame_50)
        self.verticalLayout_47.setSpacing(0)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.verticalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.frame_43 = QFrame(self.frame_50)
        self.frame_43.setObjectName(u"frame_43")
        self.frame_43.setFrameShape(QFrame.StyledPanel)
        self.frame_43.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_50 = QHBoxLayout(self.frame_43)
        self.horizontalLayout_50.setSpacing(0)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.horizontalLayout_50.setContentsMargins(0, 0, 0, 0)
        self.tabWidget_2 = QTabWidget(self.frame_43)
        self.tabWidget_2.setObjectName(u"tabWidget_2")
        self.CO2EmisisonCastingTab = QWidget()
        self.CO2EmisisonCastingTab.setObjectName(u"CO2EmisisonCastingTab")
        self.verticalLayout_48 = QVBoxLayout(self.CO2EmisisonCastingTab)
        self.verticalLayout_48.setSpacing(0)
        self.verticalLayout_48.setObjectName(u"verticalLayout_48")
        self.verticalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.frame_33 = QFrame(self.CO2EmisisonCastingTab)
        self.frame_33.setObjectName(u"frame_33")
        self.frame_33.setFrameShape(QFrame.StyledPanel)
        self.frame_33.setFrameShadow(QFrame.Raised)
        self.verticalLayout_50 = QVBoxLayout(self.frame_33)
        self.verticalLayout_50.setSpacing(5)
        self.verticalLayout_50.setObjectName(u"verticalLayout_50")
        self.verticalLayout_50.setContentsMargins(0, 0, 0, 0)
        self.frame_37 = QFrame(self.frame_33)
        self.frame_37.setObjectName(u"frame_37")
        self.frame_37.setMinimumSize(QSize(0, 100))
        self.frame_37.setMaximumSize(QSize(16777215, 100))
        self.frame_37.setFrameShape(QFrame.StyledPanel)
        self.frame_37.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_51 = QHBoxLayout(self.frame_37)
        self.horizontalLayout_51.setSpacing(0)
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.horizontalLayout_51.setContentsMargins(0, 0, 0, 0)
        self.label_16 = QLabel(self.frame_37)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setStyleSheet(u"\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    color: rgb(30, 30, 30);\n"
"    background-color: rgba(240, 240, 245, 0.6); /* subtle background */\n"
"    border: 1px solid rgb(180, 180, 185);\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    min-width: 200px;\n"
"")

        self.horizontalLayout_51.addWidget(self.label_16)


        self.verticalLayout_50.addWidget(self.frame_37)

        self.frame_38 = QFrame(self.frame_33)
        self.frame_38.setObjectName(u"frame_38")
        self.frame_38.setFrameShape(QFrame.StyledPanel)
        self.frame_38.setFrameShadow(QFrame.Raised)
        self.verticalLayout_49 = QVBoxLayout(self.frame_38)
        self.verticalLayout_49.setSpacing(0)
        self.verticalLayout_49.setObjectName(u"verticalLayout_49")
        self.verticalLayout_49.setContentsMargins(2, 2, 2, 2)
        self.CO2emissionCastingOperationTreeWidget = QTreeWidget(self.frame_38)
        __qtreewidgetitem2 = QTreeWidgetItem()
        __qtreewidgetitem2.setText(0, u"1");
        self.CO2emissionCastingOperationTreeWidget.setHeaderItem(__qtreewidgetitem2)
        self.CO2emissionCastingOperationTreeWidget.setObjectName(u"CO2emissionCastingOperationTreeWidget")
        self.CO2emissionCastingOperationTreeWidget.setStyleSheet(u"")
        self.CO2emissionCastingOperationTreeWidget.setAlternatingRowColors(True)
        self.CO2emissionCastingOperationTreeWidget.setIconSize(QSize(12, 12))
        self.CO2emissionCastingOperationTreeWidget.setUniformRowHeights(True)

        self.verticalLayout_49.addWidget(self.CO2emissionCastingOperationTreeWidget)


        self.verticalLayout_50.addWidget(self.frame_38)


        self.verticalLayout_48.addWidget(self.frame_33)

        self.tabWidget_2.addTab(self.CO2EmisisonCastingTab, "")
        self.CO2EmissionVisualizationTab = QWidget()
        self.CO2EmissionVisualizationTab.setObjectName(u"CO2EmissionVisualizationTab")
        self.horizontalLayout_29 = QHBoxLayout(self.CO2EmissionVisualizationTab)
        self.horizontalLayout_29.setSpacing(0)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.frame_36 = QFrame(self.CO2EmissionVisualizationTab)
        self.frame_36.setObjectName(u"frame_36")
        self.frame_36.setFrameShape(QFrame.StyledPanel)
        self.frame_36.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_29.addWidget(self.frame_36)

        self.tabWidget_2.addTab(self.CO2EmissionVisualizationTab, "")

        self.horizontalLayout_50.addWidget(self.tabWidget_2)


        self.verticalLayout_47.addWidget(self.frame_43)

        self.frame_39 = QFrame(self.frame_50)
        self.frame_39.setObjectName(u"frame_39")
        self.frame_39.setMinimumSize(QSize(0, 50))
        self.frame_39.setMaximumSize(QSize(16777215, 50))
        self.frame_39.setStyleSheet(u"/* Frame 5 Buttons */\n"
"#frame_39 .QPushButton {\n"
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
"#frame_39 .QPushButton:hover {\n"
"    background-color: rgb(210, 215, 220); /* Slightly darker hover color */\n"
"    color: rgb(30, 30, 35); /* Slightly darker text on hover */\n"
"}\n"
"\n"
"/* Pressed State for Frame 5 Buttons */\n"
"#frame_39 .QPushButton:pressed {\n"
"    background-color: rgb(180, 185, 190); /* Darker pressed state color */\n"
"    color: rgb(70, 70, 75); "
                        "/* Dimmer text for pressed state */\n"
"}\n"
"\n"
"/* Active State (Optional, for toggle buttons) */\n"
"#frame_39 .QPushButton:checked {\n"
"    background-color: rgb(200, 205, 210); /* Light active state color */\n"
"    color: rgb(30, 30, 35); /* Keep text readable and slightly bold */\n"
"}\n"
"/* Disabled State (Critical Addition!) */\n"
"#frame_39 .QPushButton:disabled {\n"
"        color: #777777;\n"
"        background-color: #eeeeee;\n"
"}\n"
"\n"
"/* Optional: Active/Toggled State */\n"
"#frame_39 .QPushButton:checked {\n"
"    background-color: rgb(200, 205, 210);\n"
"    color: rgb(30, 30, 35);\n"
"}\n"
"\n"
"")
        self.frame_39.setFrameShape(QFrame.StyledPanel)
        self.frame_39.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_49 = QHBoxLayout(self.frame_39)
        self.horizontalLayout_49.setSpacing(0)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.horizontalLayout_49.setContentsMargins(0, 0, 0, 0)
        self.frame_40 = QFrame(self.frame_39)
        self.frame_40.setObjectName(u"frame_40")
        self.frame_40.setMaximumSize(QSize(200, 16777215))
        self.frame_40.setStyleSheet(u"")
        self.frame_40.setFrameShape(QFrame.StyledPanel)
        self.frame_40.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_47 = QHBoxLayout(self.frame_40)
        self.horizontalLayout_47.setSpacing(0)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.newProcessCO2ProcessBtn = QPushButton(self.frame_40)
        self.newProcessCO2ProcessBtn.setObjectName(u"newProcessCO2ProcessBtn")
        sizePolicy2.setHeightForWidth(self.newProcessCO2ProcessBtn.sizePolicy().hasHeightForWidth())
        self.newProcessCO2ProcessBtn.setSizePolicy(sizePolicy2)
        self.newProcessCO2ProcessBtn.setMinimumSize(QSize(0, 0))
        self.newProcessCO2ProcessBtn.setMaximumSize(QSize(40, 40))
        self.newProcessCO2ProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.newProcessCO2ProcessBtn.setStyleSheet(u"QPushButton{background-image: url(:/icon/images/logo/newProject.png);}\n"
"\n"
"")

        self.horizontalLayout_47.addWidget(self.newProcessCO2ProcessBtn)

        self.saveProcessCO2ProcessBtn = QPushButton(self.frame_40)
        self.saveProcessCO2ProcessBtn.setObjectName(u"saveProcessCO2ProcessBtn")
        self.saveProcessCO2ProcessBtn.setMaximumSize(QSize(40, 40))
        self.saveProcessCO2ProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.saveProcessCO2ProcessBtn.setStyleSheet(u"QPushButton {background-image: url(:/icon/images/logo/diskette.png);}")

        self.horizontalLayout_47.addWidget(self.saveProcessCO2ProcessBtn)

        self.importCO2CProcessBtn = QPushButton(self.frame_40)
        self.importCO2CProcessBtn.setObjectName(u"importCO2CProcessBtn")
        self.importCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.importCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.importCO2CProcessBtn.setStyleSheet(u"QPushButton{background-image: url(:/icon/images/logo/load.png);}")

        self.horizontalLayout_47.addWidget(self.importCO2CProcessBtn)

        self.exportCO2CProcessBtn = QPushButton(self.frame_40)
        self.exportCO2CProcessBtn.setObjectName(u"exportCO2CProcessBtn")
        self.exportCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.exportCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.exportCO2CProcessBtn.setStyleSheet(u"QPushButton{background-image: url(:/icon/images/logo/export.png);}")

        self.horizontalLayout_47.addWidget(self.exportCO2CProcessBtn)


        self.horizontalLayout_49.addWidget(self.frame_40)

        self.frame_42 = QFrame(self.frame_39)
        self.frame_42.setObjectName(u"frame_42")
        self.frame_42.setFrameShape(QFrame.StyledPanel)
        self.frame_42.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_49.addWidget(self.frame_42)

        self.frame_41 = QFrame(self.frame_39)
        self.frame_41.setObjectName(u"frame_41")
        self.frame_41.setMaximumSize(QSize(250, 16777215))
        self.frame_41.setFrameShape(QFrame.StyledPanel)
        self.frame_41.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_48 = QHBoxLayout(self.frame_41)
        self.horizontalLayout_48.setSpacing(0)
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.horizontalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.addParameterCO2CProcessBtn = QPushButton(self.frame_41)
        self.addParameterCO2CProcessBtn.setObjectName(u"addParameterCO2CProcessBtn")
        self.addParameterCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.addParameterCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.addParameterCO2CProcessBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/addparameters.png);")

        self.horizontalLayout_48.addWidget(self.addParameterCO2CProcessBtn)

        self.deleteParameterCO2CProcessBtn = QPushButton(self.frame_41)
        self.deleteParameterCO2CProcessBtn.setObjectName(u"deleteParameterCO2CProcessBtn")
        self.deleteParameterCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.deleteParameterCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.deleteParameterCO2CProcessBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/deleteParameter.png);")

        self.horizontalLayout_48.addWidget(self.deleteParameterCO2CProcessBtn)

        self.editParameterCO2CProcessBtn = QPushButton(self.frame_41)
        self.editParameterCO2CProcessBtn.setObjectName(u"editParameterCO2CProcessBtn")
        self.editParameterCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.editParameterCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.editParameterCO2CProcessBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/editParameter.png);")

        self.horizontalLayout_48.addWidget(self.editParameterCO2CProcessBtn)

        self.functionParameterCO2CProcessBtn = QPushButton(self.frame_41)
        self.functionParameterCO2CProcessBtn.setObjectName(u"functionParameterCO2CProcessBtn")
        self.functionParameterCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.functionParameterCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.functionParameterCO2CProcessBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/formula.png);")

        self.horizontalLayout_48.addWidget(self.functionParameterCO2CProcessBtn)

        self.searchParameterCO2CProcessBtn = QPushButton(self.frame_41)
        self.searchParameterCO2CProcessBtn.setObjectName(u"searchParameterCO2CProcessBtn")
        self.searchParameterCO2CProcessBtn.setMaximumSize(QSize(40, 40))
        self.searchParameterCO2CProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.searchParameterCO2CProcessBtn.setStyleSheet(u"QPushButton{\n"
"	background-image: url(:/icon/images/logo/questions.png);}")

        self.horizontalLayout_48.addWidget(self.searchParameterCO2CProcessBtn)


        self.horizontalLayout_49.addWidget(self.frame_41)


        self.verticalLayout_47.addWidget(self.frame_39)


        self.horizontalLayout_39.addWidget(self.frame_50)

        self.frame_34 = QFrame(self.CO2EmissionCastingPage)
        self.frame_34.setObjectName(u"frame_34")
        self.frame_34.setMinimumSize(QSize(200, 0))
        self.frame_34.setMaximumSize(QSize(200, 16777215))
        self.frame_34.setFrameShape(QFrame.StyledPanel)
        self.frame_34.setFrameShadow(QFrame.Raised)
        self.verticalLayout_42 = QVBoxLayout(self.frame_34)
        self.verticalLayout_42.setSpacing(0)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.verticalLayout_42.setContentsMargins(0, 0, 0, 0)
        self.frame_66 = QFrame(self.frame_34)
        self.frame_66.setObjectName(u"frame_66")
        self.frame_66.setMinimumSize(QSize(0, 25))
        self.frame_66.setMaximumSize(QSize(16777215, 25))
        self.frame_66.setFrameShape(QFrame.StyledPanel)
        self.frame_66.setFrameShadow(QFrame.Raised)

        self.verticalLayout_42.addWidget(self.frame_66)

        self.frame_35 = QFrame(self.frame_34)
        self.frame_35.setObjectName(u"frame_35")
        self.frame_35.setMinimumSize(QSize(0, 250))
        self.frame_35.setMaximumSize(QSize(16777215, 250))
        self.frame_35.setStyleSheet(u"")
        self.frame_35.setFrameShape(QFrame.StyledPanel)
        self.frame_35.setFrameShadow(QFrame.Raised)
        self.verticalLayout_52 = QVBoxLayout(self.frame_35)
        self.verticalLayout_52.setObjectName(u"verticalLayout_52")
        self.verticalLayout_52.setContentsMargins(5, 0, 5, 0)
        self.castingProcessTreeLibrary = QTreeWidget(self.frame_35)
        __qtreewidgetitem3 = QTreeWidgetItem()
        __qtreewidgetitem3.setText(0, u"1");
        self.castingProcessTreeLibrary.setHeaderItem(__qtreewidgetitem3)
        self.castingProcessTreeLibrary.setObjectName(u"castingProcessTreeLibrary")
        self.castingProcessTreeLibrary.setStyleSheet(u"")
        self.castingProcessTreeLibrary.setAlternatingRowColors(True)
        self.castingProcessTreeLibrary.setIconSize(QSize(12, 12))

        self.verticalLayout_52.addWidget(self.castingProcessTreeLibrary)


        self.verticalLayout_42.addWidget(self.frame_35)

        self.frame_65 = QFrame(self.frame_34)
        self.frame_65.setObjectName(u"frame_65")
        self.frame_65.setMinimumSize(QSize(0, 180))
        self.frame_65.setMaximumSize(QSize(16777215, 180))
        self.frame_65.setStyleSheet(u"/* Frame 5 Buttons */\n"
"#frame_65 .QPushButton {\n"
"    background-position: center; /* Center align background or icon */\n"
"    background-repeat: no-repeat; /* Prevent repeating background */\n"
"    border: 1px solid rgb(200, 200, 205); /* Lighter border color */\n"
"    border-radius: 8px; /* Slightly rounded corners */\n"
"    background-color: rgb(230, 230, 235); /* Light default button color */\n"
"  \n"
"    color: rgb(50, 50, 55); /* Darker text for contrast */\n"
"}\n"
"\n"
"/* Hover State for Frame 5 Buttons */\n"
"#frame_65 .QPushButton:hover {\n"
"    background-color: rgb(210, 215, 220); /* Slightly darker hover color */\n"
"    color: rgb(30, 30, 35); /* Slightly darker text on hover */\n"
"}\n"
"\n"
"/* Pressed State for Frame 5 Buttons */\n"
"#frame_65 .QPushButton:pressed {\n"
"    background-color: rgb(180, 185, 190); /* Darker pressed state color */\n"
"    color: rgb(70, 70, 75); /* Dimmer text for pressed state */\n"
"}\n"
"\n"
"/* Active State (Optional, for toggle buttons) */\n"
"#"
                        "frame_65 .QPushButton:checked {\n"
"    background-color: rgb(200, 205, 210); /* Light active state color */\n"
"    color: rgb(30, 30, 35); /* Keep text readable and slightly bold */\n"
"}\n"
"")
        self.frame_65.setFrameShape(QFrame.StyledPanel)
        self.frame_65.setFrameShadow(QFrame.Raised)
        self.verticalLayout_43 = QVBoxLayout(self.frame_65)
        self.verticalLayout_43.setSpacing(0)
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.verticalLayout_43.setContentsMargins(5, 0, 5, 0)
        self.pieChartVisCO2ProcessBtn = QPushButton(self.frame_65)
        self.pieChartVisCO2ProcessBtn.setObjectName(u"pieChartVisCO2ProcessBtn")
        self.pieChartVisCO2ProcessBtn.setMinimumSize(QSize(0, 50))
        self.pieChartVisCO2ProcessBtn.setMaximumSize(QSize(16777215, 50))
        self.pieChartVisCO2ProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
#if QT_CONFIG(tooltip)
        self.pieChartVisCO2ProcessBtn.setToolTip(u"")
#endif // QT_CONFIG(tooltip)
        self.pieChartVisCO2ProcessBtn.setStyleSheet(u"")

        self.verticalLayout_43.addWidget(self.pieChartVisCO2ProcessBtn)

        self.barChartVisCO2ProcessBtn = QPushButton(self.frame_65)
        self.barChartVisCO2ProcessBtn.setObjectName(u"barChartVisCO2ProcessBtn")
        self.barChartVisCO2ProcessBtn.setMinimumSize(QSize(0, 50))
        self.barChartVisCO2ProcessBtn.setMaximumSize(QSize(16777215, 50))
        self.barChartVisCO2ProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
#if QT_CONFIG(tooltip)
        self.barChartVisCO2ProcessBtn.setToolTip(u"")
#endif // QT_CONFIG(tooltip)

        self.verticalLayout_43.addWidget(self.barChartVisCO2ProcessBtn)

        self.SankeyChartVisCO2ProcessBtn = QPushButton(self.frame_65)
        self.SankeyChartVisCO2ProcessBtn.setObjectName(u"SankeyChartVisCO2ProcessBtn")
        self.SankeyChartVisCO2ProcessBtn.setMaximumSize(QSize(16777215, 50))
        self.SankeyChartVisCO2ProcessBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_43.addWidget(self.SankeyChartVisCO2ProcessBtn)


        self.verticalLayout_42.addWidget(self.frame_65)

        self.frame_71 = QFrame(self.frame_34)
        self.frame_71.setObjectName(u"frame_71")
        self.frame_71.setFrameShape(QFrame.StyledPanel)
        self.frame_71.setFrameShadow(QFrame.Raised)

        self.verticalLayout_42.addWidget(self.frame_71)


        self.horizontalLayout_39.addWidget(self.frame_34)

        self.stackedWidget_2.addWidget(self.CO2EmissionCastingPage)
        self.fileTransformationPage = QWidget()
        self.fileTransformationPage.setObjectName(u"fileTransformationPage")
        self.horizontalLayout_18 = QHBoxLayout(self.fileTransformationPage)
        self.horizontalLayout_18.setSpacing(9)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(9, 9, 9, 9)
        self.simulatioOverlaysFrame1 = QFrame(self.fileTransformationPage)
        self.simulatioOverlaysFrame1.setObjectName(u"simulatioOverlaysFrame1")
        self.simulatioOverlaysFrame1.setMaximumSize(QSize(550, 16777215))
        self.simulatioOverlaysFrame1.setStyleSheet(u"")
        self.simulatioOverlaysFrame1.setFrameShape(QFrame.StyledPanel)
        self.simulatioOverlaysFrame1.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.simulatioOverlaysFrame1)
        self.verticalLayout.setSpacing(5)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.simTrasnformerFrame = QFrame(self.simulatioOverlaysFrame1)
        self.simTrasnformerFrame.setObjectName(u"simTrasnformerFrame")
        self.simTrasnformerFrame.setMinimumSize(QSize(0, 0))
        self.simTrasnformerFrame.setMaximumSize(QSize(16777215, 16777215))
        self.simTrasnformerFrame.setStyleSheet(u"/* Only simulatioOverlaysFrame1 itself gets this border */\n"
"QFrame#simTrasnformerFrame {\n"
"    border: 2px dashed rgb(180, 180, 180);\n"
"    /* or for a solid line: border: 2px solid black; */\n"
"}")
        self.simTrasnformerFrame.setFrameShape(QFrame.StyledPanel)
        self.simTrasnformerFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_67 = QVBoxLayout(self.simTrasnformerFrame)
        self.verticalLayout_67.setSpacing(0)
        self.verticalLayout_67.setObjectName(u"verticalLayout_67")
        self.verticalLayout_67.setContentsMargins(0, 0, 0, 0)
        self.simTrasnformerFrame1 = QFrame(self.simTrasnformerFrame)
        self.simTrasnformerFrame1.setObjectName(u"simTrasnformerFrame1")
        self.simTrasnformerFrame1.setFrameShape(QFrame.StyledPanel)
        self.simTrasnformerFrame1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_35 = QHBoxLayout(self.simTrasnformerFrame1)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.inFileLabel = QFrame(self.simTrasnformerFrame1)
        self.inFileLabel.setObjectName(u"inFileLabel")
        self.inFileLabel.setFrameShape(QFrame.StyledPanel)
        self.inFileLabel.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_36 = QHBoxLayout(self.inFileLabel)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.label_15 = QLabel(self.inFileLabel)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_36.addWidget(self.label_15)


        self.horizontalLayout_35.addWidget(self.inFileLabel)

        self.frame_77 = QFrame(self.simTrasnformerFrame1)
        self.frame_77.setObjectName(u"frame_77")
        self.frame_77.setFrameShape(QFrame.StyledPanel)
        self.frame_77.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_58 = QHBoxLayout(self.frame_77)
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.inputFileTransCombo = QComboBox(self.frame_77)
        self.inputFileTransCombo.setObjectName(u"inputFileTransCombo")

        self.horizontalLayout_58.addWidget(self.inputFileTransCombo)


        self.horizontalLayout_35.addWidget(self.frame_77)


        self.verticalLayout_67.addWidget(self.simTrasnformerFrame1)

        self.simTrasnformerFrame2 = QFrame(self.simTrasnformerFrame)
        self.simTrasnformerFrame2.setObjectName(u"simTrasnformerFrame2")
        self.simTrasnformerFrame2.setFrameShape(QFrame.StyledPanel)
        self.simTrasnformerFrame2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_34 = QHBoxLayout(self.simTrasnformerFrame2)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.inFIleDataLabel = QFrame(self.simTrasnformerFrame2)
        self.inFIleDataLabel.setObjectName(u"inFIleDataLabel")
        self.inFIleDataLabel.setFrameShape(QFrame.StyledPanel)
        self.inFIleDataLabel.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_37 = QHBoxLayout(self.inFIleDataLabel)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.label_23 = QLabel(self.inFIleDataLabel)
        self.label_23.setObjectName(u"label_23")

        self.horizontalLayout_37.addWidget(self.label_23)


        self.horizontalLayout_34.addWidget(self.inFIleDataLabel)

        self.frame_79 = QFrame(self.simTrasnformerFrame2)
        self.frame_79.setObjectName(u"frame_79")
        self.frame_79.setMinimumSize(QSize(250, 0))
        self.frame_79.setMaximumSize(QSize(250, 16777215))
        self.frame_79.setFrameShape(QFrame.StyledPanel)
        self.frame_79.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_45 = QHBoxLayout(self.frame_79)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.inputTransLineEdit = QLineEdit(self.frame_79)
        self.inputTransLineEdit.setObjectName(u"inputTransLineEdit")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.inputTransLineEdit.sizePolicy().hasHeightForWidth())
        self.inputTransLineEdit.setSizePolicy(sizePolicy4)
        self.inputTransLineEdit.setMinimumSize(QSize(220, 0))
        self.inputTransLineEdit.setReadOnly(True)

        self.horizontalLayout_45.addWidget(self.inputTransLineEdit)


        self.horizontalLayout_34.addWidget(self.frame_79)

        self.frame_80 = QFrame(self.simTrasnformerFrame2)
        self.frame_80.setObjectName(u"frame_80")
        self.frame_80.setFrameShape(QFrame.StyledPanel)
        self.frame_80.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_44 = QHBoxLayout(self.frame_80)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.inputFileTransBtn = QPushButton(self.frame_80)
        self.inputFileTransBtn.setObjectName(u"inputFileTransBtn")
        self.inputFileTransBtn.setMinimumSize(QSize(120, 25))
        self.inputFileTransBtn.setMaximumSize(QSize(120, 25))
        self.inputFileTransBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_44.addWidget(self.inputFileTransBtn)


        self.horizontalLayout_34.addWidget(self.frame_80)


        self.verticalLayout_67.addWidget(self.simTrasnformerFrame2)

        self.simTrasnformerFrame3 = QFrame(self.simTrasnformerFrame)
        self.simTrasnformerFrame3.setObjectName(u"simTrasnformerFrame3")
        self.simTrasnformerFrame3.setFrameShape(QFrame.StyledPanel)
        self.simTrasnformerFrame3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_33 = QHBoxLayout(self.simTrasnformerFrame3)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.outFileLabel = QFrame(self.simTrasnformerFrame3)
        self.outFileLabel.setObjectName(u"outFileLabel")
        self.outFileLabel.setFrameShape(QFrame.StyledPanel)
        self.outFileLabel.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_38 = QHBoxLayout(self.outFileLabel)
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.label_24 = QLabel(self.outFileLabel)
        self.label_24.setObjectName(u"label_24")

        self.horizontalLayout_38.addWidget(self.label_24)


        self.horizontalLayout_33.addWidget(self.outFileLabel)

        self.frame_82 = QFrame(self.simTrasnformerFrame3)
        self.frame_82.setObjectName(u"frame_82")
        self.frame_82.setFrameShape(QFrame.StyledPanel)
        self.frame_82.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_57 = QHBoxLayout(self.frame_82)
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.outputFileTransCombo = QComboBox(self.frame_82)
        self.outputFileTransCombo.setObjectName(u"outputFileTransCombo")

        self.horizontalLayout_57.addWidget(self.outputFileTransCombo)


        self.horizontalLayout_33.addWidget(self.frame_82)


        self.verticalLayout_67.addWidget(self.simTrasnformerFrame3)

        self.simTrasnformerFrame4 = QFrame(self.simTrasnformerFrame)
        self.simTrasnformerFrame4.setObjectName(u"simTrasnformerFrame4")
        self.simTrasnformerFrame4.setFrameShape(QFrame.StyledPanel)
        self.simTrasnformerFrame4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_32 = QHBoxLayout(self.simTrasnformerFrame4)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.outFileDataLabel = QFrame(self.simTrasnformerFrame4)
        self.outFileDataLabel.setObjectName(u"outFileDataLabel")
        self.outFileDataLabel.setFrameShape(QFrame.StyledPanel)
        self.outFileDataLabel.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_40 = QHBoxLayout(self.outFileDataLabel)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.label_25 = QLabel(self.outFileDataLabel)
        self.label_25.setObjectName(u"label_25")

        self.horizontalLayout_40.addWidget(self.label_25)


        self.horizontalLayout_32.addWidget(self.outFileDataLabel)

        self.frame_84 = QFrame(self.simTrasnformerFrame4)
        self.frame_84.setObjectName(u"frame_84")
        self.frame_84.setMinimumSize(QSize(250, 0))
        self.frame_84.setFrameShape(QFrame.StyledPanel)
        self.frame_84.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_46 = QHBoxLayout(self.frame_84)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.outputTansLineEdit = QLineEdit(self.frame_84)
        self.outputTansLineEdit.setObjectName(u"outputTansLineEdit")
        sizePolicy4.setHeightForWidth(self.outputTansLineEdit.sizePolicy().hasHeightForWidth())
        self.outputTansLineEdit.setSizePolicy(sizePolicy4)
        self.outputTansLineEdit.setMinimumSize(QSize(220, 0))
        self.outputTansLineEdit.setReadOnly(True)

        self.horizontalLayout_46.addWidget(self.outputTansLineEdit)


        self.horizontalLayout_32.addWidget(self.frame_84)

        self.frame_85 = QFrame(self.simTrasnformerFrame4)
        self.frame_85.setObjectName(u"frame_85")
        self.frame_85.setFrameShape(QFrame.StyledPanel)
        self.frame_85.setFrameShadow(QFrame.Raised)
        self.verticalLayout_68 = QVBoxLayout(self.frame_85)
        self.verticalLayout_68.setObjectName(u"verticalLayout_68")
        self.verticalLayout_68.setContentsMargins(9, 5, -1, -1)
        self.outputFileTransBtn = QPushButton(self.frame_85)
        self.outputFileTransBtn.setObjectName(u"outputFileTransBtn")
        self.outputFileTransBtn.setMinimumSize(QSize(120, 25))
        self.outputFileTransBtn.setMaximumSize(QSize(120, 25))
        self.outputFileTransBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_68.addWidget(self.outputFileTransBtn)


        self.horizontalLayout_32.addWidget(self.frame_85)


        self.verticalLayout_67.addWidget(self.simTrasnformerFrame4)

        self.simTrasnformerFrame5 = QFrame(self.simTrasnformerFrame)
        self.simTrasnformerFrame5.setObjectName(u"simTrasnformerFrame5")
        self.simTrasnformerFrame5.setStyleSheet(u"")
        self.simTrasnformerFrame5.setFrameShape(QFrame.StyledPanel)
        self.simTrasnformerFrame5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_42 = QHBoxLayout(self.simTrasnformerFrame5)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.fileTransformerBtn = QPushButton(self.simTrasnformerFrame5)
        self.fileTransformerBtn.setObjectName(u"fileTransformerBtn")
        self.fileTransformerBtn.setMinimumSize(QSize(150, 50))
        self.fileTransformerBtn.setMaximumSize(QSize(150, 50))
        self.fileTransformerBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.fileTransformerBtn.setStyleSheet(u"")

        self.horizontalLayout_42.addWidget(self.fileTransformerBtn)

        self.loadHDFFileBtn = QPushButton(self.simTrasnformerFrame5)
        self.loadHDFFileBtn.setObjectName(u"loadHDFFileBtn")
        self.loadHDFFileBtn.setMinimumSize(QSize(150, 50))
        self.loadHDFFileBtn.setMaximumSize(QSize(150, 50))

        self.horizontalLayout_42.addWidget(self.loadHDFFileBtn)


        self.verticalLayout_67.addWidget(self.simTrasnformerFrame5)


        self.verticalLayout.addWidget(self.simTrasnformerFrame)

        self.simDataMangFrame = QFrame(self.simulatioOverlaysFrame1)
        self.simDataMangFrame.setObjectName(u"simDataMangFrame")
        self.simDataMangFrame.setStyleSheet(u"")
        self.simDataMangFrame.setFrameShape(QFrame.StyledPanel)
        self.simDataMangFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_59 = QHBoxLayout(self.simDataMangFrame)
        self.horizontalLayout_59.setSpacing(0)
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.horizontalLayout_59.setContentsMargins(0, 0, 0, 0)
        self.hdfStructureTableWidget = QTreeWidget(self.simDataMangFrame)
        __qtreewidgetitem4 = QTreeWidgetItem()
        __qtreewidgetitem4.setText(0, u"1");
        self.hdfStructureTableWidget.setHeaderItem(__qtreewidgetitem4)
        self.hdfStructureTableWidget.setObjectName(u"hdfStructureTableWidget")

        self.horizontalLayout_59.addWidget(self.hdfStructureTableWidget)


        self.verticalLayout.addWidget(self.simDataMangFrame)


        self.horizontalLayout_18.addWidget(self.simulatioOverlaysFrame1)

        self.simulatioOverlaysFrame2 = QFrame(self.fileTransformationPage)
        self.simulatioOverlaysFrame2.setObjectName(u"simulatioOverlaysFrame2")
        self.simulatioOverlaysFrame2.setFrameShape(QFrame.StyledPanel)
        self.simulatioOverlaysFrame2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_43 = QHBoxLayout(self.simulatioOverlaysFrame2)
        self.horizontalLayout_43.setSpacing(0)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalLayout_43.setContentsMargins(0, 0, 0, 0)
        self.hdfDataTableWidget = QTableWidget(self.simulatioOverlaysFrame2)
        self.hdfDataTableWidget.setObjectName(u"hdfDataTableWidget")

        self.horizontalLayout_43.addWidget(self.hdfDataTableWidget)


        self.horizontalLayout_18.addWidget(self.simulatioOverlaysFrame2)

        self.stackedWidget_2.addWidget(self.fileTransformationPage)
        self.materialPropertyLibPage = QWidget()
        self.materialPropertyLibPage.setObjectName(u"materialPropertyLibPage")
        self.horizontalLayout_23 = QHBoxLayout(self.materialPropertyLibPage)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.frame_23 = QFrame(self.materialPropertyLibPage)
        self.frame_23.setObjectName(u"frame_23")
        self.frame_23.setMaximumSize(QSize(260, 16777215))
        self.frame_23.setFrameShape(QFrame.StyledPanel)
        self.frame_23.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_24 = QHBoxLayout(self.frame_23)
        self.horizontalLayout_24.setSpacing(0)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.materialManagementTreeWidget = QTreeWidget(self.frame_23)
        __qtreewidgetitem5 = QTreeWidgetItem()
        __qtreewidgetitem5.setText(0, u"1");
        self.materialManagementTreeWidget.setHeaderItem(__qtreewidgetitem5)
        self.materialManagementTreeWidget.setObjectName(u"materialManagementTreeWidget")

        self.horizontalLayout_24.addWidget(self.materialManagementTreeWidget)


        self.horizontalLayout_23.addWidget(self.frame_23)

        self.frame_24 = QFrame(self.materialPropertyLibPage)
        self.frame_24.setObjectName(u"frame_24")
        self.frame_24.setFrameShape(QFrame.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.frame_24)
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(0, 0, 0, 0)
        self.frame_25 = QFrame(self.frame_24)
        self.frame_25.setObjectName(u"frame_25")
        self.frame_25.setFrameShape(QFrame.StyledPanel)
        self.frame_25.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_25 = QHBoxLayout(self.frame_25)
        self.horizontalLayout_25.setSpacing(0)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(0, 0, 0, 0)
        self.materialPropertiesTableWidget = QTabWidget(self.frame_25)
        self.materialPropertiesTableWidget.setObjectName(u"materialPropertiesTableWidget")

        self.horizontalLayout_25.addWidget(self.materialPropertiesTableWidget)


        self.verticalLayout_39.addWidget(self.frame_25)

        self.frame_26 = QFrame(self.frame_24)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setMinimumSize(QSize(0, 50))
        self.frame_26.setMaximumSize(QSize(16777215, 50))
        self.frame_26.setFrameShape(QFrame.StyledPanel)
        self.frame_26.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_26 = QHBoxLayout(self.frame_26)
        self.horizontalLayout_26.setSpacing(0)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.frame_20 = QFrame(self.frame_26)
        self.frame_20.setObjectName(u"frame_20")
        self.frame_20.setMinimumSize(QSize(200, 0))
        self.frame_20.setMaximumSize(QSize(200, 16777215))
        self.frame_20.setFrameShape(QFrame.StyledPanel)
        self.frame_20.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_21 = QHBoxLayout(self.frame_20)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.newPropertyBtn = QPushButton(self.frame_20)
        self.newPropertyBtn.setObjectName(u"newPropertyBtn")
        self.newPropertyBtn.setMinimumSize(QSize(40, 40))
        self.newPropertyBtn.setMaximumSize(QSize(40, 40))
        self.newPropertyBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/newProject.png);")

        self.horizontalLayout_21.addWidget(self.newPropertyBtn)

        self.savePropertyBtn = QPushButton(self.frame_20)
        self.savePropertyBtn.setObjectName(u"savePropertyBtn")
        self.savePropertyBtn.setMinimumSize(QSize(40, 40))
        self.savePropertyBtn.setMaximumSize(QSize(40, 40))
        self.savePropertyBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/diskette.png);")

        self.horizontalLayout_21.addWidget(self.savePropertyBtn)

        self.importPropertyBtn = QPushButton(self.frame_20)
        self.importPropertyBtn.setObjectName(u"importPropertyBtn")
        self.importPropertyBtn.setMinimumSize(QSize(40, 40))
        self.importPropertyBtn.setMaximumSize(QSize(40, 40))
        self.importPropertyBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/load.png);")

        self.horizontalLayout_21.addWidget(self.importPropertyBtn)

        self.exportPropertyBtn = QPushButton(self.frame_20)
        self.exportPropertyBtn.setObjectName(u"exportPropertyBtn")
        self.exportPropertyBtn.setMinimumSize(QSize(40, 40))
        self.exportPropertyBtn.setMaximumSize(QSize(40, 40))
        self.exportPropertyBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/export.png);")

        self.horizontalLayout_21.addWidget(self.exportPropertyBtn)


        self.horizontalLayout_26.addWidget(self.frame_20)

        self.frame_21 = QFrame(self.frame_26)
        self.frame_21.setObjectName(u"frame_21")
        self.frame_21.setFrameShape(QFrame.StyledPanel)
        self.frame_21.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_26.addWidget(self.frame_21)

        self.frame_22 = QFrame(self.frame_26)
        self.frame_22.setObjectName(u"frame_22")
        self.frame_22.setMinimumSize(QSize(150, 0))
        self.frame_22.setMaximumSize(QSize(150, 16777215))
        self.frame_22.setFrameShape(QFrame.StyledPanel)
        self.frame_22.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_22 = QHBoxLayout(self.frame_22)
        self.horizontalLayout_22.setSpacing(0)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.addPropertyItemBtn = QPushButton(self.frame_22)
        self.addPropertyItemBtn.setObjectName(u"addPropertyItemBtn")
        self.addPropertyItemBtn.setMaximumSize(QSize(40, 40))
        self.addPropertyItemBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/addparameters.png);")

        self.horizontalLayout_22.addWidget(self.addPropertyItemBtn)

        self.deletePropertyItemBtn = QPushButton(self.frame_22)
        self.deletePropertyItemBtn.setObjectName(u"deletePropertyItemBtn")
        self.deletePropertyItemBtn.setMaximumSize(QSize(40, 40))
        self.deletePropertyItemBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/deleteParameter.png);")

        self.horizontalLayout_22.addWidget(self.deletePropertyItemBtn)

        self.infoPropertyBtn = QPushButton(self.frame_22)
        self.infoPropertyBtn.setObjectName(u"infoPropertyBtn")
        self.infoPropertyBtn.setMaximumSize(QSize(40, 40))
        self.infoPropertyBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/questions.png);")

        self.horizontalLayout_22.addWidget(self.infoPropertyBtn)


        self.horizontalLayout_26.addWidget(self.frame_22)


        self.verticalLayout_39.addWidget(self.frame_26)


        self.horizontalLayout_23.addWidget(self.frame_24)

        self.stackedWidget_2.addWidget(self.materialPropertyLibPage)
        self.loadToolsPage = QWidget()
        self.loadToolsPage.setObjectName(u"loadToolsPage")
        self.loadToolsPage.setStyleSheet(u"")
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
        self.driveTreeView.setMinimumSize(QSize(0, 0))
        self.driveTreeView.setStyleSheet(u"")
        self.driveTreeView.setDragEnabled(True)
        self.driveTreeView.setDragDropOverwriteMode(True)
        self.driveTreeView.setAlternatingRowColors(False)
        self.driveTreeView.setIconSize(QSize(12, 12))
        self.driveTreeView.setUniformRowHeights(False)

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
        self.loadTreeView.setStyleSheet(u"")
        self.loadTreeView.setDragEnabled(True)
        self.loadTreeView.setDragDropOverwriteMode(True)
        self.loadTreeView.setIconSize(QSize(12, 12))
        self.loadTreeView.setUniformRowHeights(True)
        self.loadTreeView.setAllColumnsShowFocus(False)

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


        self.horizontalLayout_15.addWidget(self.bgApp)

        MainWindow.setCentralWidget(self.centeralSheet)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(1)
        self.stackedWidget_2.setCurrentIndex(1)
        self.tabWidget_2.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText("")
        self.topLabel.setText(QCoreApplication.translate("MainWindow", u"GJSlim Platform", None))
        self.lowLable.setText(QCoreApplication.translate("MainWindow", u"Modern Style", None))
        self.toggleBtn.setText(QCoreApplication.translate("MainWindow", u"To hide", None))
#if QT_CONFIG(tooltip)
        self.topoBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Design Optimization", None))
#endif // QT_CONFIG(tooltip)
        self.topoBtn.setText(QCoreApplication.translate("MainWindow", u"Design Optimization and Simulation", None))
#if QT_CONFIG(tooltip)
        self.castBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Casting", None))
#endif // QT_CONFIG(tooltip)
        self.castBtn.setText(QCoreApplication.translate("MainWindow", u"Casting Process", None))
#if QT_CONFIG(tooltip)
        self.overlaysBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Simulation Overlayers", None))
#endif // QT_CONFIG(tooltip)
        self.overlaysBtn.setText(QCoreApplication.translate("MainWindow", u"Simulation Overlayers", None))
#if QT_CONFIG(tooltip)
        self.experimentBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Experimental Validation", None))
#endif // QT_CONFIG(tooltip)
        self.experimentBtn.setText(QCoreApplication.translate("MainWindow", u"Experimental Validation", None))
        self.toolBtn.setText(QCoreApplication.translate("MainWindow", u"Tools", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u" Casting Operation", None))
        self.castBtn1.setText(QCoreApplication.translate("MainWindow", u"CO2 Emission Assessment", None))
        self.castBtn2.setText(QCoreApplication.translate("MainWindow", u"Casting Simulation", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Design Optimization", None))
        self.topoBtn2.setText(QCoreApplication.translate("MainWindow", u"3D Visualization", None))
        self.topoBtn1.setText(QCoreApplication.translate("MainWindow", u"Plot", None))
        self.topoBtn3.setText(QCoreApplication.translate("MainWindow", u"Test3", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Experimental Validation", None))
        self.shaoeBtn1.setText(QCoreApplication.translate("MainWindow", u"Result Comparison", None))
        self.shapeBtn2.setText(QCoreApplication.translate("MainWindow", u"Model Calibration", None))
        self.shapeBtn3.setText(QCoreApplication.translate("MainWindow", u"Experimental Results", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Fatigue Analysis", None))
        self.fatBtn1.setText(QCoreApplication.translate("MainWindow", u"Fatigue Test 1", None))
        self.fatBtn2.setText(QCoreApplication.translate("MainWindow", u"Fatigue Test 2", None))
        self.fatBtn3.setText(QCoreApplication.translate("MainWindow", u"Fatigue Test 3", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Simulation Overlayers", None))
        self.materialManagementMenuBtn.setText(QCoreApplication.translate("MainWindow", u"Materials Management", None))
        self.fileTransformMenuBtn.setText(QCoreApplication.translate("MainWindow", u"File Transformer", None))
        self.simBtn3.setText(QCoreApplication.translate("MainWindow", u"Simulation Overlayers 2", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Tools", None))
        self.toolBtn1.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.toolBtn3.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.toolBtn2.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"GJSlim Digital Twin Platfrom", None))
        self.titelLabel.setText("")
        self.minimBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.maximBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.exitBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.label_7.setText("")
        self.addModel.setText("")
        self.addResults.setText("")
        self.showResult.setText("")
        self.deleteItems.setText("")
        self.exportModel.setText("")
        self.displayOptionGB.setTitle(QCoreApplication.translate("MainWindow", u"Display Option", None))
        self.wireFrameRBtn.setText(QCoreApplication.translate("MainWindow", u"Wireframe", None))
        self.solidRadioBtn.setText(QCoreApplication.translate("MainWindow", u"Solid", None))
        self.showMeshCheckBox.setText(QCoreApplication.translate("MainWindow", u"Show Mesh", None))
        self.xyView.setText("")
        self.yxView.setText("")
        self.xzView.setText("")
        self.zxView.setText("")
        self.yzView.setText("")
        self.zyView.setText("")
        self.xyzView.setText("")
        self.label_19.setText(QCoreApplication.translate("MainWindow", u" Selection:", None))
        self.selectionComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"No Selection", None))
        self.selectionComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"Single Node", None))
        self.selectionComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"Multiple Nodes", None))
        self.selectionComboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"Single Element", None))
        self.selectionComboBox.setItemText(4, QCoreApplication.translate("MainWindow", u"Multiple Elements", None))

        self.xAxisCrossRbtn.setText(QCoreApplication.translate("MainWindow", u"X-Axis", None))
        self.yAxisCrossRbtn.setText(QCoreApplication.translate("MainWindow", u"Y-Axis", None))
        self.radioButton_2.setText(QCoreApplication.translate("MainWindow", u"Z-Axis", None))
        self.noneAxisCrossRbtn.setText(QCoreApplication.translate("MainWindow", u"None", None))
        self.resultVisulaizationGB.setTitle(QCoreApplication.translate("MainWindow", u"Result Visualization", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Color Maps:", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Min:", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Max:", None))
        self.autoRangeBtn.setText("")
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"High:", None))
        self.filterRangeHigh.setSuffix("")
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"Criteria 1:", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"Criteria 2:", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"Low:", None))
        self.filterModeCombo.setItemText(0, QCoreApplication.translate("MainWindow", u"Between", None))
        self.filterModeCombo.setItemText(1, QCoreApplication.translate("MainWindow", u"Below", None))
        self.filterModeCombo.setItemText(2, QCoreApplication.translate("MainWindow", u"Above", None))
        self.filterModeCombo.setItemText(3, QCoreApplication.translate("MainWindow", u"Safety", None))

        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Filter Mode:", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"Safety Factor:", None))
        self.showColotBarCheck.setText(QCoreApplication.translate("MainWindow", u"Show Color Bar", None))
        self.showThresholdCheck.setText(QCoreApplication.translate("MainWindow", u"Show Threshold", None))
        self.informationGB.setTitle(QCoreApplication.translate("MainWindow", u"Information", None))
        self.topoPlotImportFile.setText(QCoreApplication.translate("MainWindow", u"Import Files", None))
        self.topoPlotselectnone.setText(QCoreApplication.translate("MainWindow", u"Select None", None))
        self.topoPlotRemoveEntry.setText(QCoreApplication.translate("MainWindow", u"Remove", None))
        self.topoPlotExport.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.topoPlotselectall.setText(QCoreApplication.translate("MainWindow", u"Select All", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"File", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"X-Axis", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Y-Axis", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Z-Axis", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Plot", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Chart", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Calculate CO\u2082 emissions for the casting process", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.CO2EmisisonCastingTab), QCoreApplication.translate("MainWindow", u"Casting Parameters", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.CO2EmissionVisualizationTab), QCoreApplication.translate("MainWindow", u"Visualization", None))
#if QT_CONFIG(tooltip)
        self.newProcessCO2ProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Add new item", None))
#endif // QT_CONFIG(tooltip)
        self.newProcessCO2ProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.saveProcessCO2ProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Save", None))
#endif // QT_CONFIG(tooltip)
        self.saveProcessCO2ProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.importCO2CProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Import", None))
#endif // QT_CONFIG(tooltip)
        self.importCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.exportCO2CProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Export", None))
#endif // QT_CONFIG(tooltip)
        self.exportCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.addParameterCO2CProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Add item", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(statustip)
        self.addParameterCO2CProcessBtn.setStatusTip("")
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(whatsthis)
        self.addParameterCO2CProcessBtn.setWhatsThis("")
#endif // QT_CONFIG(whatsthis)
#if QT_CONFIG(accessibility)
        self.addParameterCO2CProcessBtn.setAccessibleName("")
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
        self.addParameterCO2CProcessBtn.setAccessibleDescription("")
#endif // QT_CONFIG(accessibility)
        self.addParameterCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.deleteParameterCO2CProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Delete item", None))
#endif // QT_CONFIG(tooltip)
        self.deleteParameterCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.editParameterCO2CProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Edit item", None))
#endif // QT_CONFIG(tooltip)
        self.editParameterCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.functionParameterCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
#if QT_CONFIG(tooltip)
        self.searchParameterCO2CProcessBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Material library", None))
#endif // QT_CONFIG(tooltip)
        self.searchParameterCO2CProcessBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pieChartVisCO2ProcessBtn.setText(QCoreApplication.translate("MainWindow", u"Pie Chart", None))
        self.barChartVisCO2ProcessBtn.setText(QCoreApplication.translate("MainWindow", u"Bar Chart", None))
        self.SankeyChartVisCO2ProcessBtn.setText(QCoreApplication.translate("MainWindow", u"Sankey Diagram", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Input File Format:", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"Input File", None))
        self.inputTransLineEdit.setText(QCoreApplication.translate("MainWindow", u"No file selected\u2026", None))
        self.inputFileTransBtn.setText(QCoreApplication.translate("MainWindow", u"Browse", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"Output File Format:", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Output FIle:", None))
        self.outputTansLineEdit.setText(QCoreApplication.translate("MainWindow", u"No file selected\u2026", None))
        self.outputFileTransBtn.setText(QCoreApplication.translate("MainWindow", u"Browse", None))
        self.fileTransformerBtn.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.loadHDFFileBtn.setText(QCoreApplication.translate("MainWindow", u"Load HDF File", None))
        self.newPropertyBtn.setText("")
        self.savePropertyBtn.setText("")
        self.importPropertyBtn.setText("")
        self.exportPropertyBtn.setText("")
        self.addPropertyItemBtn.setText("")
        self.deletePropertyItemBtn.setText("")
        self.infoPropertyBtn.setText("")
        self.importToolBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.deleteToolBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.clearToolBtn.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.saveToolBtn.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.infoToolBtn.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"v1.0.0", None))
    # retranslateUi

