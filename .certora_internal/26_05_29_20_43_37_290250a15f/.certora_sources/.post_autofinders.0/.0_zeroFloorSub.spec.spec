methods{
    function zeroFloorSub(uint256,uint256) external returns (uint256) envfree;
}

rule checkZeroFloorSub(){
    uint256 x;
    uint256 y;
    mathint result = zeroFloorSub(x,y);
    assert y < x ? result == x - y : result == 0;
}