methods {
    function max(uint256, uint256) external returns (uint256) envfree;
}

rule max_returnUint() {
    uint256 x;
    uint256 y;
    if (x >= y) {
        mathint returnValue = max@withrevert(x, y);
        assert returnValue == x;
        assert !lastReverted;
    } else {
        mathint returnValue = max@withrevert(x, y);
        assert returnValue == y;
        assert !lastReverted;
    }
}
