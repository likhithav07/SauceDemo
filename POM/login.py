from object_repository.login_site import Login_Locators
login = Login_Locators()


class Login_page:
    def __init__(self, driver):
        self.driver=driver



    def login_field(self,username):
        a = self.driver.find_element(*login.usn)
        a.clear()
        a.send_keys(username)


    def password_field(self,password):
        b = self.driver.find_element(*login.pwd)
        b.clear()
        b.send_keys(password)


    def login_button(self):
        self.driver.find_element(*login.login).click()