//SPDX-License-Identifier: MIT
pragma solidity 0.8.25;

contract SetX {
    /// Solidity
    uint256 public x;

    function setX(uint256 _x) external {
        require(_x > x, "x must be greater than the previous value");
        x = _x;
    }
}

