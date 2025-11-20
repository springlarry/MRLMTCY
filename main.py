
import argparse
import json
import sys
from src.utils.importer import BOMImporter
from src.calculator import ReliabilityCalculator

def main():
    parser = argparse.ArgumentParser(description="GJB/z 299 Reliability Calculator")
    parser.add_argument("--bom", help="Path to BOM CSV file")
    parser.add_argument("--pn", help="Single Part Number to calculate")
    parser.add_argument("--env", default="GB", help="Environment Code (GB, GF, GM, etc.)")
    parser.add_argument("--temp", type=float, default=25.0, help="Temperature (C)")
    parser.add_argument("--quality", default="COMMERCIAL", help="Quality Level")

    args = parser.parse_args()

    calc = ReliabilityCalculator()

    if args.bom:
        print(f"Importing BOM from {args.bom}...")
        try:
            importer = BOMImporter()
            rows = importer.import_csv(args.bom)
            for row in rows:
                calc.add_component_from_dict(row)
        except Exception as e:
            print(f"Error reading BOM: {e}")
            sys.exit(1)

    elif args.pn:
        print(f"Calculating for single part: {args.pn}")
        # Construct a mock BOM row
        row = {
            "RefDes": "U1",
            "PartNumber": args.pn,
            "Environment": args.env,
            "Temperature": args.temp,
            "Quality": args.quality,
            # Assume some default operating stress for single part lookup
            "Power_Operating": 0.01,
            "Voltage_Operating": 5.0
        }
        calc.add_component_from_dict(row)

    else:
        parser.print_help()
        sys.exit(0)

    result = calc.calculate_module_reliability()

    print("\n" + "="*40)
    print(" RELIABILITY PREDICTION REPORT (GJB/z 299 Simplified)")
    print("="*40)
    print(f"Total Failure Rate (Failures/10^6h): {result['Module_Failure_Rate_FITS']:.4f}")
    print(f"MTBF (Hours):                        {result['MTBF_Hours']:.2f}")
    print("-" * 40)
    print("Component Breakdown:")
    print(f"{'RefDes':<10} {'PartNumber':<20} {'Type':<15} {'Lambda(10^-6)':<15}")
    for comp in result['Component_Details']:
        print(f"{comp['RefDes']:<10} {comp['PartNumber']:<20} {comp['Type']:<15} {comp['FailureRate']:.4f}")
    print("="*40)

if __name__ == "__main__":
    main()
