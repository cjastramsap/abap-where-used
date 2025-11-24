import os

from pyrfc import Connection, CommunicationError, ABAPApplicationError, LogonError

class ConnectionConfig:

    def __init__(self):
        self.keys = ["USER", "ASHOST", "CLIENT", "SYSNR", "LANGUAGE", "PASSWD", "MSHOST", "MSSERV", "SNC_PARTNERNAME"]
        self.env_values = {}
        self.user = None
        self.ashost = None
        self.client = None
        self.sysnr = None
        self.language = None
        self.passwd = None
        self.mshost = None
        self.msserv = None
        self.snc_partnername = None

    def __getitem__(self, key):
        return self.env_values[key]

    def __str__(self):
        env_values_copy = self.env_values.copy()
        env_values_copy["PASSWD"] = "****"
        return f'ConnectionConfig: {env_values_copy}'

    def get_from_environment(self):
        for key in self.keys:
            value = os.getenv(key, None)
            self.env_values[key] = value

        self.user = self.env_values["USER"]
        self.ashost = self.env_values["ASHOST"]
        self.client = self.env_values["CLIENT"]
        self.sysnr = self.env_values["SYSNR"]
        self.language = self.env_values["LANGUAGE"]
        self.passwd = self.env_values["PASSWD"]
        self.mshost = self.env_values["MSHOST"]
        self.msserv = self.env_values["MSSERV"]
        self.snc_partnername = self.env_values["SNC_PARTNERNAME"]

        return self

    def is_valid(self):
        is_valid = False
        message = "Config is valid"
        if self.snc_partnername:
            is_valid = self.ashost and self.client and self.sysnr
            message = "Check ASHOST, CLIENT and SYSNR"
        else:
            is_valid = self.ashost and self.client and self.sysnr and self.user and self.passwd
            message = "Check ASHOST, CLIENT, SYSNR, USER and PASSWD"

        return is_valid, message
    

    def get_rfc_connection(self):
        try:
            if self.snc_partnername:
                connection = Connection(snc_partnername=self.snc_partnername,
                                        ashost=self.ashost,
                                        sysnr=self.sysnr,
                                        client=self.client)
            else:
                connection = Connection(ashost=self.ashost,
                                        sysnr=self.sysnr,
                                        client=self.client,
                                        user=self.user,
                                        passwd=self.passwd)

            return connection
        except:
            print("ERROR")