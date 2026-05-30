methods{
    function count() external returns(uint256) envfree;
    function increment() external envfree;
}


rule checkCountValidity() {
    // Grabbing the initial state of the count variable
    uint256 PrecallCountValue = count();

    // Call to increment()
    increment();
    increment();
    increment();

    // Grabbing the state of count after the increment() calls
    uint256 PostcallCountValue = count();

    // Assertions
    assert PrecallCountValue == 0, "Hello i failed";
    assert PostcallCountValue == PrecallCountValue + 3;
}
