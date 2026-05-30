/// CVL
methods {
    function average(uint256, uint256) external returns (uint256) envfree;
}

rule average_overflow() {
    uint256 x;
    uint256 y;

    mathint returnVal = average(x, y);

    assert returnVal == (x + y) / 2;
}
