methods {
    function isWhitelisted(address) external returns (bool) envfree;
}

//property: “the caller can successfully call register() if and only if they pay at least 0.05 ETH”.
rule theCallerCanCallRegisterIfTheyPay() {
    env e;
    require !isWhitelisted(e.msg.sender), "Not WhiteListed";
    require nativeBalances[e.msg.sender] >= 5 * 10 ^ 16, "Balance insufficient";
    register@withrevert(e);
    assert !lastReverted <=> (e.msg.value >= 5 * 10 ^ 16) && isWhitelisted(e.msg.sender), "Value less than 0.05ETH";
}

//Property:The function reverts when an incorrect value is sent
rule theFunctionRevertWhenAnIncorrectValueIsSent() {
    env e;

    register@withrevert(e);

    assert (e.msg.value < 5 * 10 ^ 16) => lastReverted;
}

//Suppose we want to formally verify balance updates where msg.sender’s balance decreases by msg.value and the contract’s balance increases by the same amount.
rule contractBalanceChangesCorrectly(env n) {
    mathint balanceBefore = nativeBalances[currentContract];
    require n.msg.sender != currentContract;

    register(n);

    mathint balanceAfter = nativeBalances[currentContract];
    assert balanceAfter == balanceBefore + n.msg.value;
}

//Property: The rule below states that the only possible reasons for reverting are the following:
//the sender is already whitelisted
//the sender’s balance is insufficient
//the sender didn’t transfer enough funds
rule checkAllRevertCases() {
    env e;
    mathint balanceBefore = nativeBalances[e.msg.sender];
    bool _isWhitelisted = isWhitelisted(e.msg.sender);
    mathint valueSent = e.msg.value;

    register@withrevert(e);

    assert lastReverted <=> (_isWhitelisted || balanceBefore < valueSent || valueSent < 5 * 10 ^ 16);
}
