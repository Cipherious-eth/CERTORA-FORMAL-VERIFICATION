rule totalSupplyIntegrityCheck(env e, method f, calldataarg args) filtered { f -> !f.isView } {
    mathint totalSupplyBefore = totalSupply(e);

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
