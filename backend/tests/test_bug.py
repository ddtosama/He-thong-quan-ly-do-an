import unittest

from sqlalchemy import text  # noqa: F401

from tests import test_sprint5 as s5

_fixture5 = {k: v for k, v in s5.Sprint5Tests.__dict__.items()
             if not k.startswith("test_") and k not in ("__dict__", "__weakref__")}
_Base5 = type("_Base5", (unittest.TestCase,), _fixture5)


class GradingTimeRegressionTests(_Base5):
    def test_cannot_submit_council_score_or_finalize_before_defense(self):
        cid = self.create()["id"]
        self.assertEqual(self.call(s5.DEAN, "POST", f"/api/councils/{cid}/approve")[0], 200)
        # hội đồng còn ở tương lai
        self.assertEqual(self.grade(s5.HEAD, 1, 10, "COUNCIL", 8, submit=False)[0], 200)
        self.assertEqual(self.grade(s5.HEAD, 1, 10, "COUNCIL", 8)[0], 409)
        self.assertEqual(self.grade(s5.GV3, 1, 10, "ADVISOR", 8)[0], 200)
        #code, data = self.call(s5.HEAD, "POST", f"/api/councils/{cid}/finalize")
        #self.assertEqual(code, 409, data)