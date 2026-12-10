from source_code import utils


class FakeCursor:
    def __init__(self, fail=False):
        self.fail = fail
        self.description = [("value",)]
        self.closed = False
        self.executed = None

    def execute(self, query, params=None):
        self.executed = (query, params)
        if self.fail:
            raise RuntimeError("query failed")

    def fetchall(self):
        return [{"value": 42}]

    def nextset(self):
        self.description = None
        return False

    def close(self):
        self.closed = True


class FakeConnection:
    def __init__(self, cursor):
        self.open = True
        self.fake_cursor = cursor
        self.committed = False
        self.rolled_back = False
        self.closed = False

    def cursor(self):
        return self.fake_cursor

    def commit(self):
        self.committed = True

    def rollback(self):
        self.rolled_back = True

    def close(self):
        self.open = False
        self.closed = True


def test_query_returns_rows_and_closes_connection(monkeypatch):
    cursor = FakeCursor()
    connection = FakeConnection(cursor)
    monkeypatch.setattr(utils.pymysql, "connect", lambda **kwargs: connection)
    utils.db_meta.update({"dbname": "food", "user": "test", "pass": "secret"})

    status, rows = utils.connectAndSendQuery("SELECT %s", (42,))

    assert status == 0
    assert rows == [{"value": 42}]
    assert cursor.executed == ("SELECT %s", (42,))
    assert connection.committed
    assert connection.closed
    assert cursor.closed


def test_query_failure_rolls_back_and_closes(monkeypatch):
    cursor = FakeCursor(fail=True)
    connection = FakeConnection(cursor)
    monkeypatch.setattr(utils.pymysql, "connect", lambda **kwargs: connection)
    utils.db_meta.update({"dbname": "food", "user": "test", "pass": "secret"})

    status, rows = utils.connectAndSendQuery("INVALID SQL")

    assert status == 1
    assert rows == []
    assert connection.rolled_back
    assert connection.closed
    assert cursor.closed
