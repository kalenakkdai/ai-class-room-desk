class ThemeManager:
    @staticmethod
    def get_pink_theme():
        return """
            /* Main application style */
            QMainWindow, QDialog {
                background-color: #FFE6F3;
                color: #4A0025;
            }
            
            /* Labels */
            QLabel {
                color: #4A0025;
            }
            
            /* Buttons */
            QPushButton {
                background-color: #FF80BE;
                border: 1px solid #FF4D94;
                padding: 5px;
                border-radius: 3px;
                color: #FFFFFF;
            }
            QPushButton:hover {
                background-color: #FF4D94;
            }
            
            /* Input fields */
            QTextEdit, QLineEdit, QPlainTextEdit {
                background-color: #FFFFFF;
                border: 1px solid #FF80BE;
                color: #4A0025;
                border-radius: 3px;
            }
            
            /* Dropdowns */
            QComboBox {
                background-color: #FFFFFF;
                border: 1px solid #FF80BE;
                color: #4A0025;
                border-radius: 3px;
                padding: 3px;
            }
            
            /* Checkboxes and Radio buttons */
            QCheckBox, QRadioButton {
                color: #4A0025;
            }
            
            /* Tabs */
            QTabWidget::pane {
                border: 1px solid #FF80BE;
                background-color: #FFE6F3;
            }
            QTabBar::tab {
                background-color: #FFB6D9;
                color: #4A0025;
                padding: 5px 10px;
                border: 1px solid #FF80BE;
            }
            QTabBar::tab:selected {
                background-color: #FF80BE;
                color: #FFFFFF;
            }
            
            /* Scrollbars */
            QScrollBar {
                background-color: #FFE6F3;
                border: 1px solid #FF80BE;
            }
            QScrollBar::handle {
                background-color: #FF80BE;
            }
        """ 