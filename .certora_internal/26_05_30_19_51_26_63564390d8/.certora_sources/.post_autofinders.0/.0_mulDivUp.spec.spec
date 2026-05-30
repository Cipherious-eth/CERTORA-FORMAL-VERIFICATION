methods {
    function mulDivUp(uint256, uint256, uint256) external returns (uint256) envfree;
}

rule mulDivUp_roundOrRevert_optimized() {
    uint256 x;
    uint256 y;
    uint256 denominator;

    mathint result = mulDivUp@withrevert(x, y, denominator);

    assert (denominator == 0 || x * y > max_uint256) => lastReverted;

    assert ((x * y) % denominator == 0) => result == x * y / denominator;
    assert ((x * y) % denominator > 0) => result == (x * y / denominator) + 1;
}
