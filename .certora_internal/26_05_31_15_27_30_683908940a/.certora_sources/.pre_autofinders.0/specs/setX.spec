methods {
    function setX(uint256) external envfree;
}

rule setXImplicationImplementation() {
    uint256 _x;
    mathint x_before = x();
    setX@withrevert(_x);
    bool success = !lastReverted;
    mathint x_after = x();

    assert success => (x_before < x_after);
    assert (x_after > x_before) => success;
}

rule setXBiconditionalImplementation() {
    uint256 _x;
    mathint x_before = x();
    setX@withrevert(_x);
    bool success = !lastReverted;
    mathint x_after = x();

    assert success <=> (x_after > x_before);
}
