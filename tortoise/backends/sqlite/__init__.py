from .client import SqliteClient, SqliteClientWithRegexpSupport
client_class = SqliteClient

def get_client_class(db_info: dict):
    pass