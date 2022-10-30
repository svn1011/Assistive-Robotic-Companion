# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main1BfwRuf.ui'
##
## Created by: Qt User Interface Compiler version 6.1.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
import subprocess as sp

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(647, 479)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.Tabs = QTabWidget(self.centralwidget)
        self.Tabs.setObjectName(u"Tabs")
        self.Tabs.setStyleSheet(u"font: 10pt \"Gill Sans Ultra Bold Condensed\";")
        self.Tabs.setTabBarAutoHide(False)
        self.Main = QWidget()
        self.Main.setObjectName(u"Main")
        self.horizontalLayout = QHBoxLayout(self.Main)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.DETECTOR = QPushButton()
        self.DETECTOR.setObjectName(u"DETECTOR")
        sizePolicy = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.DETECTOR.sizePolicy().hasHeightForWidth())
        self.DETECTOR.setSizePolicy(sizePolicy)
        self.DETECTOR.setStyleSheet(u"font: 700 24pt \"Rockwell Condensed\";\n""")
        self.DETECTOR.clicked.connect(self.Run_Script)

        self.horizontalLayout.addWidget(self.DETECTOR)

        self.ASSISTANT = QPushButton(self.Main)
        self.ASSISTANT.setObjectName(u"ASSISTANT")
        sizePolicy.setHeightForWidth(self.ASSISTANT.sizePolicy().hasHeightForWidth())
        self.ASSISTANT.setSizePolicy(sizePolicy)
        self.ASSISTANT.setStyleSheet(u"font: 700 24pt \"Rockwell Condensed\";\n""")
        self.ASSISTANT.clicked.connect(self.Speak)

        self.horizontalLayout.addWidget(self.ASSISTANT)

        self.Tabs.addTab(self.Main, "")
        self.Settings = QWidget()
        self.Settings.setObjectName(u"Settings")
        self.DarkMode = QRadioButton(self.Settings)
        self.DarkMode.setObjectName(u"DarkMode")
        self.DarkMode.setGeometry(QRect(10, 20, 191, 61))
        font = QFont()
        font.setPointSize(24)
        font.setBold(True)
        font.setItalic(False)
        self.DarkMode.setFont(font)
        self.DarkMode.setStyleSheet(u"font: 700 24pt \"Rockwell Condensed\";\n""")
        self.DarkMode.setIconSize(QSize(50, 50))
        self.Tabs.addTab(self.Settings, "")

        self.verticalLayout.addWidget(self.Tabs)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.Tabs.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.DETECTOR.setText(QCoreApplication.translate("MainWindow", u"DETECTOR", None))
        self.ASSISTANT.setText(QCoreApplication.translate("MainWindow", u"ASSISTANT", None))
        self.Tabs.setTabText(self.Tabs.indexOf(self.Main), QCoreApplication.translate("MainWindow", u"Main", None))
        self.DarkMode.setText(QCoreApplication.translate("MainWindow", u"Dark Mode", None))
        self.Tabs.setTabText(self.Tabs.indexOf(self.Settings), QCoreApplication.translate("MainWindow", u"Settings", None))
    # retranslateUi
    
    def Run_Script(self):
        print("Running the Code")
        #sp.call('python3 SoftwareV9-1.py', shell=True)
        self.p = QProcess()
        self.p.start("python3", ['SoftwareV9-1.py'])
      
    def Speak(self):
        print("Speaking")
        #sp.call('python3 Assistant.py', shell=True)
        self.q = QProcess()
        self.q.start("python3", ['Assistant.py'])
        
    def clock(self):
        hour = time.strftime("%I")
        minute = time.strftime("%M")
        second = time.strftime("%S")
        zone = time.strftime("%p")
        
        self.CLOCK.setText(QCoreApplication.translate("MainWindow", hour + ":" + minute + ":" + second + " " + zone, None))
        # self.button_3.after(1000)

