methods {
    function counter() external returns (uint256) envfree;
    function owner() external returns (address) envfree;
}

//Invariant: Only the owner can successfully call increment()”;
rule OnlyOwnerCanCallIncrement() {
    env e;
    address currentOwner = owner();
    increment@withrevert(e);
    assert !lastReverted => currentOwner == e.msg.sender;
}
