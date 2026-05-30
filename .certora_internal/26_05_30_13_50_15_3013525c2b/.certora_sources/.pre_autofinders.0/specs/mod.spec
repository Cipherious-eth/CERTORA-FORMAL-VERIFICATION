methods {
    function mod(uint256, uint256) external returns (uint256) envfree;
}

rule checkMod() {
    uint256 x;
    uint256 y;
    mathint result = mod(x, y);
    assert result != x => x >= y;
}
