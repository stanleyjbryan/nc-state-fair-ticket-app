# Reads the MySQL login from config.ini so no password is stored in the code.
# Copy config.example.ini to config.ini and fill in your own MySQL details.
import configparser, os

_parser = configparser.ConfigParser()
_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.ini")
if not _parser.read(_path):
    raise FileNotFoundError("config.ini not found. Copy config.example.ini to config.ini and add your MySQL login.")

DB_CONFIG = dict(_parser["mysql"])
