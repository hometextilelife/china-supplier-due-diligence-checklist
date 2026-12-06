#!/usr/bin/env python3
"""
China 18-Digit Unified Social Credit Code (USCC / 统一社会信用代码) Offline Validator & Decoder
Standard: GB 32100-2015 (National Standard of the People's Republic of China)

Zero external dependencies (Python 3.8+ standard library only).
Maintained as part of the open-source China Supplier Due-Diligence Checklist:
  https://www.sinodossier.com/tools/uscc-decoder
"""

from __future__ import annotations

import argparse
import json
import sys

CHARSET = "0123456789ABCDEFGHJKLMNPQRTUWXY"
CHAR_TO_VAL = {ch: idx for idx, ch in enumerate(CHARSET)}
WEIGHTS = [1, 3, 9, 27, 19, 26, 16, 17, 20, 29, 25, 13, 8, 24, 10, 30, 28]

REG_AUTHORITIES = {
    "1": "Institutional Organization (机构编制)",
    "5": "Civil Affairs / NGO (民政)",
    "9": "Market Supervision / Commercial Enterprise (市场监管 / SAMR)",
    "Y": "Other Registration Authority",
}

ENTITY_TYPES_SAMR = {
    "1": "Enterprise / Limited Liability Company (企业 — Eligible for OEM/Factory or Trading Co.)",
    "2": "Sole Proprietorship / Individual Business (个体工商户 — High risk for B2B export wiring)",
    "3": "Farmers' Specialized Cooperative (农民专业合作社)",
}

PROVINCE_PREFIX = {
    "11": "Beijing",
    "12": "Tianjin",
    "13": "Hebei",
    "21": "Liaoning",
    "31": "Shanghai",
    "32": "Jiangsu (Major Electronics / Medical / Industrial Belt)",
    "33": "Zhejiang (Yiwu / Ningbo / Hangzhou / Wenzhou Manufacturing Belt)",
    "34": "Anhui",
    "35": "Fujian (Xiamen / Quanzhou / Zhangzhou Export Belt)",
    "36": "Jiangxi",
    "37": "Shandong (Qingdao / Weifang / Linyi Belt)",
    "41": "Henan",
    "42": "Hubei",
    "43": "Hunan",
    "44": "Guangdong (Shenzhen / Dongguan / Guangzhou / Foshan / Zhongshan Belt)",
    "45": "Guangxi",
    "50": "Chongqing",
    "51": "Sichuan",
    "61": "Shaanxi",
}

CITY_CLUSTERS = {
    "4403": "Shenzhen, Guangdong (Electronics, IoT, Medical OEM, Beauty-Tech)",
    "4401": "Guangzhou, Guangdong (Cosmetics, Apparel, Consumer Goods, Trading)",
    "4419": "Dongguan, Guangdong (Hardware, Molding, Batteries, Consumer Electronics)",
    "4406": "Foshan, Guangdong (Home Appliances, Furniture, Ceramics)",
    "4420": "Zhongshan, Guangdong (Lighting, Small Appliances)",
    "4413": "Huizhou, Guangdong (Lithium Batteries, Audio, Electronics)",
    "3205": "Suzhou, Jiangsu (Precision Medical Devices, Industrial Automation)",
    "3204": "Changzhou, Jiangsu (Medical Devices, Solar/Energy, Furniture)",
    "3302": "Ningbo, Zhejiang (Home Appliances, Auto Parts, Export Trading)",
    "3307": "Jinhua / Yiwu, Zhejiang (General Merchandise, Hardware, Trading)",
    "3301": "Hangzhou, Zhejiang (E-Commerce Brands, Smart Home, Textiles)",
    "3502": "Xiamen, Fujian (LED Lighting, Stone, Outdoor Gear)",
}


def decode_uscc(raw_code: str) -> dict:
    code = "".join(ch for ch in (raw_code or "").upper() if not ch.isspace())
    result = {
        "input": raw_code,
        "normalized": code,
        "valid_format": False,
        "valid_checksum": False,
        "authority": None,
        "entity_type": None,
        "admin_code": None,
        "region": None,
        "org_code_9digit": None,
        "expected_check_char": None,
        "actual_check_char": None,
        "risk_flags": [],
    }

    if len(code) != 18:
        result["risk_flags"].append(f"Invalid length ({len(code)} chars; official Chinese USCC is strictly 18 characters).")
        return result

    invalid_chars = [ch for ch in code if ch not in CHAR_TO_VAL]
    if invalid_chars:
        result["risk_flags"].append(
            f"Contains illegal characters {invalid_chars} (GB 32100-2015 forbids I, O, Z, S, V)."
        )
        return result

    result["valid_format"] = True

    total = sum(CHAR_TO_VAL[code[i]] * WEIGHTS[i] for i in range(17))
    check_idx = (31 - (total % 31)) % 31
    expected_char = CHARSET[check_idx]
    actual_char = code[17]

    result["expected_check_char"] = expected_char
    result["actual_check_char"] = actual_char
    result["valid_checksum"] = expected_char == actual_char
    if not result["valid_checksum"]:
        result["risk_flags"].append(
            f"Checksum mismatch: 18th char is '{actual_char}', expected '{expected_char}' (possible typo or altered business license PDF)."
        )

    auth_code = code[0]
    type_code = code[1]
    admin_code = code[2:8]
    org_code = code[8:17]

    result["authority"] = REG_AUTHORITIES.get(auth_code, f"Unknown authority code ({auth_code})")
    if auth_code == "9":
        result["entity_type"] = ENTITY_TYPES_SAMR.get(type_code, f"Other SAMR entity type ({type_code})")
        if type_code == "2":
            result["risk_flags"].append(
                "Entity is a Sole Proprietorship (个体工商户, prefix '92'), NOT a Limited Liability factory. Verify carefully before wiring B2B deposits."
            )
    else:
        result["entity_type"] = f"Non-commercial entity class ({auth_code}{type_code})"
        result["risk_flags"].append("Prefix does not start with '9' (SAMR commercial enterprise).")

    result["admin_code"] = admin_code
    result["region"] = CITY_CLUSTERS.get(admin_code[:4]) or PROVINCE_PREFIX.get(admin_code[:2]) or f"China Admin Area {admin_code}"
    result["org_code_9digit"] = f"{org_code[:8]}-{org_code[8]}"

    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate and decode an 18-digit Chinese Unified Social Credit Code (GB 32100-2015)."
    )
    parser.add_argument("uscc", help="18-digit Chinese USCC from the supplier's business license")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    res = decode_uscc(args.uscc)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        status = "PASS (Valid GB 32100-2015 Checksum)" if res["valid_checksum"] else "FAIL"
        print(f"USCC:        {res['normalized']}")
        print(f"Status:      {status}")
        if res["valid_format"]:
            print(f"Authority:   {res['authority']}")
            print(f"Entity Type: {res['entity_type']}")
            print(f"Region:      {res['region']} (Code {res['admin_code']})")
            print(f"Org Code:    {res['org_code_9digit']}")
        if res["risk_flags"]:
            print("Risk Flags:")
            for flag in res["risk_flags"]:
                print(f"  - {flag}")
        print("\nNext step — Free overseas registry + CPSC recall check:")
        print("  https://www.sinodossier.com/tools/cert-check")

    sys.exit(0 if res["valid_checksum"] else 1)


if __name__ == "__main__":
    main()
