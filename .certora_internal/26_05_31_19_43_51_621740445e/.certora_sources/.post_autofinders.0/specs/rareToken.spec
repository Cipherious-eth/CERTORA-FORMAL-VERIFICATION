rule totalSupplyMustRemainConstant(){
    env e;
    mathint totalSupplyBefore = totalSupply(e);
    
    method f;
    calldataarg args;
    f(e,args);

    mathint totalSupplyAfter = totalSupply(e);

    assert totalSupplyBefore == totalSupplyAfter;
}