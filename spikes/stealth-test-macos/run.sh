#!/bin/bash
# Requires Xcode Command Line Tools:  xcode-select --install
set -e
cd "$(dirname "$0")"
swiftc -O StealthTest.swift -o StealthTest
./StealthTest
