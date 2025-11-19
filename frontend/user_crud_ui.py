# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'user_crud.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(499, 417)
        self.verticalLayout_2 = QVBoxLayout(Dialog)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")

        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")

        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.label2 = QLabel(Dialog)
        self.label2.setObjectName(u"label2")

        self.verticalLayout_2.addWidget(self.label2)

        self.label1 = QLabel(Dialog)
        self.label1.setObjectName(u"label1")

        self.verticalLayout_2.addWidget(self.label1)

        self.users_list = QTableWidget(Dialog)
        self.users_list.setObjectName(u"users_list")

        self.verticalLayout_2.addWidget(self.users_list)

        self.name_input = QLineEdit(Dialog)
        self.name_input.setObjectName(u"name_input")

        self.verticalLayout_2.addWidget(self.name_input)

        self.code_input = QLineEdit(Dialog)
        self.code_input.setObjectName(u"code_input")

        self.verticalLayout_2.addWidget(self.code_input)

        self.update_button = QPushButton(Dialog)
        self.update_button.setObjectName(u"update_button")

        self.verticalLayout_2.addWidget(self.update_button)

        self.add_button = QPushButton(Dialog)
        self.add_button.setObjectName(u"add_button")

        self.verticalLayout_2.addWidget(self.add_button)

        self.delete_button = QPushButton(Dialog)
        self.delete_button.setObjectName(u"delete_button")

        self.verticalLayout_2.addWidget(self.delete_button)

        self.refresh_button = QPushButton(Dialog)
        self.refresh_button.setObjectName(u"refresh_button")

        self.verticalLayout_2.addWidget(self.refresh_button)

        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.verticalLayout_2.addWidget(self.buttonBox)


        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label2.setText(QCoreApplication.translate("Dialog", u"Name_input", None))
        self.label1.setText(QCoreApplication.translate("Dialog", u"Code_input", None))
        self.update_button.setText(QCoreApplication.translate("Dialog", u"Update", None))
        self.add_button.setText(QCoreApplication.translate("Dialog", u"Add", None))
        self.delete_button.setText(QCoreApplication.translate("Dialog", u"Delete", None))
        self.refresh_button.setText(QCoreApplication.translate("Dialog", u"Refresh", None))
    # retranslateUi

