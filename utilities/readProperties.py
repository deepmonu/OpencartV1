import configparser
import os

config = configparser.RawConfigParser()
full_path = config.read(os.path.abspath(os.curdir)+"/configurations/config.ini")


class ReadConfig():
    @staticmethod
    def getApplicationURL():
        url = (config.get('commonInfo', 'baseURL'))
        return url

    @staticmethod
    def getUseremail():
        useremail = (config.get('commonInfo', 'email'))
        return useremail

    @staticmethod
    def getPassword():
        password = (config.get('commonInfo', 'password'))
        return password

    # Testing above methods - optional Code
# ReadConfig.getApplicationURL()
# print(ReadConfig.getApplicationURL())
# print(ReadConfig.getUseremail())