methods {
    function isWhitelisted(address) external returns (bool) envfree;
}

//property: “the caller can successfully call register() if and only if they pay at least 0.05 ETH”.
rule theCallerCanCallRegisterIfTheyPay() {
    env e;
    require(!isWhitelisted(e.msg.sender), "Not WhiteListed");
    register@withrevert(e);
    assert !lastReverted <=> (e.msg.value >= 5 * 10 ^ 16), "Value less than 0.05ETH";
}
