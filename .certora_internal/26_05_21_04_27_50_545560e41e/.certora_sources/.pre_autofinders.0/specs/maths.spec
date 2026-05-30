methods {
    function add(uint256, uint256) external returns (uint256) envfree;
}

rule checkAdd() {
    uint256 a;
    uint256 b;
    require(a + b > max_uint256, "Overflow Expected");
    add@withrevert(a, b);

    assert lastReverted;
}
