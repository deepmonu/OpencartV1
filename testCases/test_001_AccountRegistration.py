import pytest

from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistration import AccountRegistration
from utilities import randomeString
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_001_AccountReg:
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()

    @pytest.mark.regression
    def test_account_reg(self, setup):
        self.logger.info("**** Test_001_AccountReg Started ****")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.logger.info("Launching application")
        self.driver.maximize_window()

        self.hp = HomePage(self.driver)
        self.logger.info("clicking on MyAccount --> register")
        self.hp.clickMyAccount()
        self.hp.clickRegister()

        self.logger.info("Providing customer details for registration")
        self.regpage = AccountRegistration(self.driver)

        self.regpage.setFirstName("Jhon")
        self.regpage.setLastName("Canedy")
        self.email = randomeString.random_string_generator()+'@gmail.com'
        self.regpage.setEmail(self.email)
        self.regpage.setTelephone("656565555")
        self.regpage.setPassword("abcxyz")
        self.regpage.setConfirmPassword("abcxyz")
        self.regpage.setPrivacyPolicy()
        self.regpage.clickContinue()
        self.confmsg = self.regpage.getconfirmationmsg()
        self.driver.close()
        if self.confmsg == "Your Account Has Been Created!":
            self.logger.info("Account registation passed")
            assert True
        else:
            os.getcwd()
            self.driver.save_screenshot(os.path.abspath(os.curdir)+"/screenshots/"+"test_account_reg.png")
            self.logger.error("Account registration is failed.")
            self.driver.close()
            assert False
        self.logger.info("**** Test_001_AccountReg Finished ****")