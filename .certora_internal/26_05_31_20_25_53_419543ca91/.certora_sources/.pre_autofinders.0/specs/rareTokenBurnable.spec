rule totalSupplyIntegrityCheck() {
    env e;
    mathint totalSupplyBefore = totalSupply(e);

    method f;
    calldataarg args;
    f(e, args);

    mathint totalSupplyAfter = totalSupply(e);

    if (f.selector == sig:mint(address, uint256).selector) {
        assert totalSupplyAfter >= totalSupplyBefore;
    } else if (f.selector == sig:burn(uint256).selector) {
        assert totalSupplyAfter <= totalSupplyBefore;
    } else {
        assert totalSupplyAfter == totalSupplyBefore;
    }
}
