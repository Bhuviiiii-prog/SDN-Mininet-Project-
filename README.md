# SDN-Mininet-Project-
Traffic classification System


Problem Statement Traditional network switches forward traffic based on MAC addresses without understanding the nature of the application. This project implements an SDN-based Traffic Classification System that identifies network protocols (TCP, UDP, and ICMP) in real-time. By utilizing the POX controller and Mininet, the system demonstrates: Controller-Switch Interaction: Using packet_in events to inspect new flows. Match-Action Flow Rules: Installing explicit OpenFlow rules to handle traffic efficiently. Performance Monitoring: Real-time analysis of traffic distribution across different protocols.

Setup & Execution Steps Follow these steps to reproduce the environment and run the simulation on a Linux system (Fedora/Ubuntu).

Prerequisites

## Update your package list first
sudo apt update

## Install Mininet and Open vSwitch
sudo apt install mininet openvswitch-switch -y

## Start and enable the Open vSwitch service
sudo systemctl start openvswitch-switch
sudo systemctl enable openvswitch-switch

# Installation & Deployment

1.Clone the POX Controller: git clone https://github.com/noxrepo/pox

2.Deploy the Script: Place the traffic_classifier.py file into the pox/ directory.

3.Start the Controller: Navigate to the pox directory and run: ./pox.py log.level --DEBUG traffic_classifier

4.Initialize Mininet Topology: In a new terminal, create a single switch topology with 3 hosts: sudo mn --topo single,3 --controller remote

Expected Output & Testing Scenarios Scenario 1: ICMP Validation (Connectivity) Action: Run h1 ping -c 4 h2 in the Mininet CLI.
Expected Output: The controller should log "Classification: ICMP" and the ping should show 0% packet loss.

Scenario 2: High Volume Traffic (TCP/UDP) Action: Run iperf h1 h2 for TCP or h1 iperf -s -u & h2 iperf -c 10.0.0.1 -u for UDP.

Expected Output: The controller console will display updated distribution statistics, showing the percentage of traffic belonging to each protocol.