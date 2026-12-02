"""Assignment 2: Numeric types - Batch Fee Calculator."""

from decimal import Decimal


def calculate_batch_fee(
    batch_size: int, rate: Decimal, discount_pct: Decimal = Decimal("0")
) -> Decimal:
   
    if batch_size < 1:
        raise ValueError("batch_size must be at least 1")
    if discount_pct < 0 or discount_pct > 100:
        raise ValueError("discount_pct must be between 0 and 100")

    total = batch_size * rate
    total = total - total * discount_pct / 100
    return total.quantize(Decimal("0.01"))  # Keep 2 decimal places


def split_fee(total: Decimal, num_parts: int) -> tuple[Decimal, Decimal]:
   
    if num_parts < 1:
        raise ValueError("num_parts must be at least 1")

    amount_per_part = total // num_parts  # // gives the whole part
    remainder = total % num_parts  # % gives what is left over
    return amount_per_part.quantize(Decimal("0.01")), remainder.quantize(
        Decimal("0.01")
    )


def format_inr(amount: Decimal) -> str:
    
    return f"₹{amount:,.2f}"


def show_division_behaviour() -> None:
    
    print("7/2      ", f"{7 / 2:.3f}", 7 // 2) 
   


fee = calculate_batch_fee(10, Decimal("1500"), Decimal("10"))
print("Fee:", fee)
print("Split:", split_fee(Decimal("13500"), 4))
print("Formatted:", format_inr(fee))

print()
show_division_behaviour()
