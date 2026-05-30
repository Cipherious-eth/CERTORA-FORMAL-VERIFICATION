methods {
    function add(uint256, uint256) external returns (uint256) envfree;
}

rule CheckAddRevertWhenOverflowOrReturnsCorrectValue() {
    uint256 x;
    uint256 y;
    mathint _sum = x + y;
    if (_sum > max_uint256) {
        //do stuff
        mathint result = add@withrevert(x, y);
        assert lastReverted;
    } else {
        //do stuff
        mathint result = add@withrevert(x, y);
        assert !lastReverted;
        assert _sum == result;
    }
}
