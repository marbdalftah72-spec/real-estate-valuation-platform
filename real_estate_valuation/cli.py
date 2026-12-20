"""Command line interface."""
import argparse, json, sys
from .models import Property
from .engine import ValuationEngine
from . import mortgage, rental
from .reporting import to_markdown
from .utils import format_currency, format_percent

def build_parser():
    ap=argparse.ArgumentParser(prog="real-estate-valuation",description="Real Estate Valuation Platform")
    sub=ap.add_subparsers(dest="command",required=True)
    v=sub.add_parser("value"); v.add_argument("--sqft",type=float,default=1800)
    v.add_argument("--bedrooms",type=int,default=3); v.add_argument("--bathrooms",type=float,default=2)
    v.add_argument("--year-built",type=int,default=2005); v.add_argument("--city",default="Austin")
    v.add_argument("--rent-monthly",type=float,default=2600); v.add_argument("--json",action="store_true")
    m=sub.add_parser("mortgage"); m.add_argument("--principal",type=float,default=400000)
    m.add_argument("--rate",type=float,default=0.065); m.add_argument("--years",type=int,default=30)
    r=sub.add_parser("rental"); r.add_argument("--price",type=float,default=450000)
    r.add_argument("--rent",type=float,default=2600); r.add_argument("--expenses",type=float,default=700)
    sub.add_parser("demo")
    return ap

def main(argv=None):
    args=build_parser().parse_args(argv)
    if args.command=="value":
        prop=Property(sqft=args.sqft,bedrooms=args.bedrooms,bathrooms=args.bathrooms,
                      year_built=args.year_built,city=args.city,rent_monthly=args.rent_monthly)
        result=ValuationEngine().value(prop)
        print(json.dumps(result.to_dict(),indent=2) if args.json else to_markdown(prop,result))
    elif args.command=="mortgage":
        pay=mortgage.monthly_payment(args.principal,args.rate,args.years)
        print(f"Monthly payment: {format_currency(pay)}")
        print(f"Total interest: {format_currency(mortgage.total_interest(args.principal,args.rate,args.years))}")
    elif args.command=="rental":
        print(f"Gross yield: {format_percent(rental.gross_yield(args.price,args.rent))}")
        print(f"Monthly cashflow: {format_currency(rental.monthly_cashflow(args.rent,args.expenses))}")
        print(f"One percent rule: {rental.one_percent_rule(args.price,args.rent)}")
    elif args.command=="demo":
        prop=Property(sqft=1800,bedrooms=3,bathrooms=2,year_built=2005,city="Austin",rent_monthly=2600)
        print(to_markdown(prop,ValuationEngine().value(prop)))
        print(f"Mortgage example: {format_currency(mortgage.monthly_payment(400000,0.065,30))}/month")
    return 0

if __name__=="__main__":
    sys.exit(main())
