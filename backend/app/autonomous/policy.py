AUTO_RESPONSE_POLICY = {

    "Critical": True,

    "High": False,

    "Medium": False,

    "Low": False,

}


class PolicyEngine:

    @staticmethod
    def can_execute(severity):

        return AUTO_RESPONSE_POLICY.get(
            severity,
            False,
        )