methods {
    function min(uint256, uint256) external returns (uint256) envfree;
}

rule checkMin() {
    uint256 x;
    uint256 y;
    mathint result = min@withrevert(x, y);
    if (x >= y) {
        assert result == y;
    } else {
        assert result == x;
    }
}
