# Problem statement: https://adventofcode.com/2021/day/16

# I hated it and I never want to see it again

from math import prod

day_title = "Packet Decoder"

hex_to_bin = {
    "0": "0000",
    "1": "0001",
    "2": "0010",
    "3": "0011",
    "4": "0100",
    "5": "0101",
    "6": "0110",
    "7": "0111",
    "8": "1000",
    "9": "1001",
    "A": "1010",
    "B": "1011",
    "C": "1100",
    "D": "1101",
    "E": "1110",
    "F": "1111",
}


def bits_gen(hex_str: str):
    for char in hex_str:
        for bit in hex_to_bin[char]:
            yield bit


def read_packet(binary_str: str, index: int):
    version = binary_str[index : index + 3]
    version = int(version, 2)
    typeid = binary_str[index + 3 : index + 6]
    typeid = int(typeid, 2)
    index += 6
    if typeid == 4:
        # read literal value
        value = ""
        while True:
            first = binary_str[index]
            value += binary_str[index + 1 : index + 5]
            index += 5
            if first == "0":
                break
        value = int(value, 2)
        return (dict(version=version, typeid=typeid, value=value), index)
    # this is an operator type
    length_type = int(binary_str[index])
    index += 1
    if length_type == 0:
        total_bits = int(binary_str[index : index + 15], 2)
        index += 15
        end = index + total_bits
        children = []
        while index < end:
            packet, index = read_packet(binary_str, index)
            children.append(packet)
    else:
        total_subpackets = int(binary_str[index : index + 11], 2)
        index += 11
        children = []
        for _ in range(total_subpackets):
            packet, index = read_packet(binary_str, index)
            children.append(packet)
    return (dict(version=version, typeid=typeid, children=children), index)


def sum_versions(packet):
    total = packet["version"] + sum(sum_versions(c) for c in packet.get("children", []))
    return total


def part1(text_input: str) -> int:
    binary_str = "".join(hex_to_bin[c] for c in text_input)
    packet, _ = read_packet(binary_str, 0)
    return sum_versions(packet)


def calculate(packet):
    typeid = packet["typeid"]
    if typeid == 4:
        return packet["value"]
    elif typeid == 0:
        return sum(calculate(p) for p in packet["children"])
    elif typeid == 1:
        return prod(calculate(p) for p in packet["children"])
    elif typeid == 2:
        return min(calculate(p) for p in packet["children"])
    elif typeid == 3:
        return max(calculate(p) for p in packet["children"])
    elif typeid == 5:
        return int(calculate(packet["children"][0]) > calculate(packet["children"][1]))
    elif typeid == 6:
        return int(calculate(packet["children"][0]) < calculate(packet["children"][1]))
    elif typeid == 7:
        return int(calculate(packet["children"][0]) == calculate(packet["children"][1]))


def part2(text_input: str) -> int:
    binary_str = "".join(hex_to_bin[c] for c in text_input)
    packet, _ = read_packet(binary_str, 0)
    return calculate(packet)


test_input = "8A004A801A8002F478"
test_input_2 = "620080001611562C8802118E34"
test_input_3 = "C0015000016115A2E0802F182340"
test_input_4 = "A0016C880162017C3686B18A3D4780"


def test_part1():
    assert part1(test_input) == 16
    assert part1(test_input_2) == 12
    assert part1(test_input_3) == 23
    assert part1(test_input_4) == 31


def test_part2():
    assert part2("C200B40A82") == 3
    assert part2("04005AC33890") == 54
    assert part2("880086C3E88112") == 7
    assert part2("CE00C43D881120") == 9
    assert part2("D8005AC2A8F0") == 1
    assert part2("F600BC2D8F") == 0
    assert part2("9C005AC2F8F0") == 0
    assert part2("9C0141080250320F1802104A08") == 1
