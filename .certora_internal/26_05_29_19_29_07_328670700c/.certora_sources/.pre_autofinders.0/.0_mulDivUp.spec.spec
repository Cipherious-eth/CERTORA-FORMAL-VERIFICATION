methods{
    function mulDivUp(uint256,uint256,uint256) external returns(uint256) envfree ;
}
rule checkMulDivUp(){
     uint256 x;
     uint256 y;
     uint256 z;
     if (z == 0){
        mathint result = mulDivUp@withrevert(x,y,z);
        assert lastReverted;
     }else if( y * x > max_uint256){
        mathint result = mulDivUp@withrevert(x,y,z);
        assert lastReverted;
     }else if(y*x % z == 0){
        mathint result = mulDivUp@withrevert(x,y,z);
        assert !lastReverted;
        assert result == (y*x )/ z ;
       
     }else{
        mathint result = mulDivUp@withrevert(x,y,z);
        assert !lastReverted;
        assert result == (y*x )/ z + 1 ;
     }

}