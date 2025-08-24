from main import *  # Import the main file

GLOBAL_STATE = False

class Functions(Ui_MainWindow):

    def uiDefinations(self):   
        
        # Set window properties
        self.setWindowTitle("GJSLim Digital Twin Platform")  # Set window title
        
        # Set the window to be frameless
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        

        # Close button action
        self.exitBtn.clicked.connect(self.close)

        # Minimize button action
        self.minimBtn.clicked.connect(self.showMinimized)
        
        # Maximize/Restore button action
        self.maximBtn.clicked.connect(lambda: Functions.toggleMaximizeRestore(self))
        #Set the home page
        self.stackedWidget_2.setCurrentWidget(self.visualizationTab)
        # Drop shadow effect for visual enhancement
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(15)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(0)
        self.shadow.setColor(QColor(0, 0, 0, 100))
        self.bgApp.setGraphicsEffect(self.shadow)
        
        # RESIZE WINDOW
        self.sizegrip = QSizeGrip(self.frame_size_grip)
        self.sizegrip.setStyleSheet("width: 20px; height: 20px; margin 0px; padding: 0px;")


      
        # titleLabel mouse events
        def dobleClickMaximizeRestore(event):
            # IF DOUBLE CLICK CHANGE STATUS
            if event.type() == QEvent.MouseButtonDblClick:
                QTimer.singleShot(250, lambda: Functions.toggleMaximizeRestore(self))
        def mousePressEvent(event):
            if event.buttons() == Qt.LeftButton:
                self.dragPos = event.globalPos() - self.frameGeometry().topLeft()
                event.accept()
        def mouseMoveEvent(event):
            if self.dragPos:
                self.move(event.globalPos() - self.dragPos)
                event.accept()
                
        self.titelLabel.mouseDoubleClickEvent = dobleClickMaximizeRestore
        
        # Make titleLabel draggable
        
        self.titelLabel.mousePressEvent = mousePressEvent
        self.titelLabel.mouseMoveEvent = mouseMoveEvent

        # CUSTOM GRIPS
        self.left_grip = CustomGrip(self, Qt.LeftEdge, True)
        self.right_grip = CustomGrip(self, Qt.RightEdge, True)
        self.top_grip = CustomGrip(self, Qt.TopEdge, True)
        self.bottom_grip = CustomGrip(self, Qt.BottomEdge, True)

        # Initialize dragging variables
        self.dragPos = None
    
    def resize_grips(self):
        
        self.left_grip.setGeometry(0, 10, 10, self.height())
        self.right_grip.setGeometry(self.width() - 10, 10, 10, self.height())
        self.top_grip.setGeometry(0, 0, self.width(), 10)
        self.bottom_grip.setGeometry(0, self.height() - 10, self.width(), 10)  

    def toggleMaximizeRestore(self):
        global GLOBAL_STATE
        status = GLOBAL_STATE
        if status:
            self.showNormal()
            GLOBAL_STATE = False
            
            self.maximBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/resize.png);")
        else:
            self.showMaximized()
            GLOBAL_STATE = True
            
            self.maximBtn.setStyleSheet(u"background-image: url(:/icon/images/logo/reduce.png);")
            
 
        
    def uiButtons(self):
        # Menu Button
        
        self.toggleBtn.clicked.connect(lambda: Functions.toggleMenu(self, 290, True))
        self.castBtn.clicked.connect(lambda: Functions.toggleSubMenu(self, 200, self.castingSubMenu, self.castBtn))
        self.topoBtn.clicked.connect(lambda: Functions.toggleSubMenu(self, 200, self.topoSubMenu, self.topoBtn))
        self.experimentBtn.clicked.connect(lambda: Functions.toggleSubMenu(self, 200, self.shapeSubMenu, self.experimentBtn))
        self.toolBtn.clicked.connect(lambda: Functions.toggleSubMenu(self, 200, self.toolsSubMenu, self.toolBtn))
        self.overlaysBtn.clicked.connect(lambda: Functions.toggleSubMenu(self, 200, self.overlaysSubMenu, self.overlaysBtn))
        
    def subMenuButtons(self):
        # SUBMENU BUTTONS
        self.toolBtn1.clicked.connect(lambda: Functions.subBtnClidked(self, self.loadToolsPage))
        self.castBtn1.clicked.connect(lambda: Functions.subBtnClidked(self, self.CO2EmissionCastingPage))
        self.topoBtn1.clicked.connect(lambda: Functions.subBtnClidked(self, self.topologyPlot))
        # self.topoBtn2.clicked.connect(lambda: Functions.subBtnClidked(self, self.topologyPlot_2))
        self.topoPlotRemoveEntry.clicked.connect(lambda: TopologyPlotting.remove_selected_files(self))
        # Connect the Abaqus import button
        # self.pushButton_10.clicked.connect(lambda:ParameterExtractor.import_abaqus_file(self))
        self.pushButton_2.clicked.connect(lambda: TopologyPlotting.plot_selected_data(self))
        # Add this new line for HDF to CSV export
        self.topoPlotExport.clicked.connect(lambda: TopologyPlotting.export_hdf_to_csv(self))
        self.materialManagementMenuBtn.clicked.connect(lambda: Functions.subBtnClidked(self, self.materialPropertyLibPage))
        self.fileTransformMenuBtn.clicked.connect(lambda: Functions.subBtnClidked(self, self.fileTransformationPage))
        
        
    def subBtnClidked(self, page):
        # Navigate to the selected page
        if page in [self.stackedWidget_2.widget(i) for i in range(self.stackedWidget_2.count())]:
            self.stackedWidget_2.setCurrentWidget(page)
        else:
            print("Error: Page not found in stacked widget.")
        
    def toggleSubMenu(self, Size, Page, btn):
        width = self.extraleftBox.width()
        maxExtend = Size
        standard = 0
        
        if width == 0 or self.stackedWidget.currentWidget() != Page:
            widthExtended = maxExtend
        else:
            widthExtended = standard
            
        # ANIMATION
        
        self.animation = QPropertyAnimation(self.extraleftBox, b"minimumWidth")
        
        self.animation.setStartValue(width)
        self.animation.setEndValue(widthExtended)
        self.animation.setEasingCurve(QEasingCurve.InOutQuart)
        self.animation.start()
        self.stackedWidget.setCurrentWidget(Page)
        
        btnName = btn.objectName()
        
        Functions.resetStyle(self, btnName) # RESET ANOTHERS BUTTONS SELECTED
        def selectMenu(getStyle):
            select = getStyle + Settings.MENU_SELECTED_STYLESHEET
            return select
        btn.setStyleSheet(selectMenu(btn.styleSheet())) # SELECT MENU
        


                            
    # RESET SELECTION
    def resetStyle(self, widget):
        for w in self.menuBox.findChildren(QPushButton):
            if w.objectName() != widget:
                w.setStyleSheet(Functions.deselectMenu(w.styleSheet()))
                
    # DESELECT MENU
    def deselectMenu(getStyle):
        deselect = getStyle.replace(Settings.MENU_SELECTED_STYLESHEET, "")
        return deselect
            

        
        
        
    def toggleMenu(self, Size, Enabled):
        if Enabled:
            width = self.menuBox.width()
            maxExtend = Size
            standard = 60
            
            if width == 60:
                widthExtended = maxExtend
            else:
                widthExtended = standard
                
                
            # ANIMATION
            
            self.animation = QPropertyAnimation(self.menuBox, b"minimumWidth")
            
            self.animation.setStartValue(width)
            self.animation.setEndValue(widthExtended)
            self.animation.setEasingCurve(QEasingCurve.InOutQuart)
            self.animation.start()
            
            
            
            

