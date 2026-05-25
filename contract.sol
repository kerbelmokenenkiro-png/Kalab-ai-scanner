// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract VulnerableBank {
    mapping(address => uint) public balances;

    function withdraw() public {
        uint bal = balances[msg.sender];
        require(bal > 0);

        // ሆን ብለን AIው እንዲይዘው አደገኛውን የ Reentrancy ስህተት እንከታለን
        // ሂሳቡ ሳይቀነስ በፊት ገንዘቡን ወደ ውጭ ይልካል (.call{value:)
        (bool sent, ) = msg.sender.call{value: bal}("");
        require(sent, "Failed to send Ether");

        balances[msg.sender] = 0;
    }
}
