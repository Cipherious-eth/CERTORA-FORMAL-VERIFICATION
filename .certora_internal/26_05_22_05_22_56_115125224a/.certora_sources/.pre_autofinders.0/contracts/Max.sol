//SPDX-License-Identifier : MIT
pragma solidity 0.8.25;

contract Max {
    /// Solidity
    function max(uint256 x, uint256 y) external pure returns (uint256 z) {
        assembly {
            z := xor(x, mul(xor(x, y), gt(y, x)))
        }
    }
}
