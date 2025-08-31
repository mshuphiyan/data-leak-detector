# agent/policy_engine/evaluator.py

def evaluate_policies(findings):
    """
    Returns a policy result dict:
    {
        'violation': True/False,
        'reason': "...",
        'actions': ["warn", "blur", "log"]
    }
    """

    if findings["keywords"] or findings["urls"] or findings["pii"]:
        return {
            "violation": True,
            "reason": "Detected sensitive keywords or production URLs",
            "actions": ["warn", "blur", "log"]
        }
    
    return {
        "violation": False,
        "reason": "No sensitive content found",
        "actions": []
    }
