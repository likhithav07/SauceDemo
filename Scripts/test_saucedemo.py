from POM.login import Login_page
from generic_utilities.sauce import read_excel
from time import sleep


usn, pwd = read_excel()


def test_case(setup):
    login_action = Login_page(setup)


    login_action.login_field(usn)
    sleep(2)
    login_action.password_field(pwd)
    sleep(2)
    login_action.login_button()
    sleep(2)
