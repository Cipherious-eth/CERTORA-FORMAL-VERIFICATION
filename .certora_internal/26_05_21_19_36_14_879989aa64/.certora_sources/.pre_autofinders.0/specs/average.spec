/// CVL
methods {
    function average(uint256, uint256) external returns (uint256) envfree;
}

rule average_overflowIgnored() {
    uint256 x;
    uint256 y;
    mathint returnValue = average(x, y);
    uint256 numerator = require_uint256(x + y);
    uint256 expectedValue = require_uint256(numerator / 2);
    assert returnValue == expectedValue;
}
