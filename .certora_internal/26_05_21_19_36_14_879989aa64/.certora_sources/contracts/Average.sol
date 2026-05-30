//SPDX-License-Identifier: MIT
pragma solidity 0.8.25;

contract Average {
    /// Solidity
    function average(uint256 x, uint256 y) external pure returns (uint256) {
        unchecked {
            return (x + y) / 2;
        }
    }
}

