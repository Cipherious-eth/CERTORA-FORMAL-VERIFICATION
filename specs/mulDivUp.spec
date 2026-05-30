methods {
    function mulDivUp(uint256, uint256, uint256) external returns (uint256) envfree;
}

rule mulDivUp_roundUp() {
    uint256 x;
    uint256 y;
    uint256 denominator;

    mathint result = mulDivUp(x, y, denominator);
    assert ((x * y) % denominator > 0) => result == (x * y / denominator) + 1;
}

rule mulDivUp_noRoundUp() {
    uint256 x;
    uint256 y;
    uint256 denominator;
    mathint result = mulDivUp(x, y, denominator);
    assert (((x * y) % denominator) == 0) => result == (x * y) / denominator;
}

rule mulDivUp_revertsOnDivisionByZero() {
    uint256 x;
    uint256 y;
    uint256 denominator;

    mathint result = mulDivUp@withrevert(x, y, denominator);
    assert (denominator == 0) => lastReverted;
}

rule mulDivUp_revertsOnOverflow() {
    uint256 x;
    uint256 y;
    uint256 denominator;
    mathint result = mulDivUp@withrevert(x, y, denominator);
    assert (x * y) > max_uint256 => lastReverted;
}
