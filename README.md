# mini-mobile-money-wallet
A terminal wallet simulation built in Python. It is a learning project
and uses no real money.

## Features
- Check balance (starts at 5000 FCFA)
- Send money to a 9-digit number
- Confirm or cancel before sending
- View transaction history

## How to run
You need Python 3. or higher

## Protecting users from mistakes
- Rejects numbers that are not 9 digits
- Rejects text, zero and negative amounts
- Blocks payments larger than the balance
- Asks for confirmation before sending

## What I learned
Entering a negative amount would have given the sender more money
instead of taking it away. I fixed this by first checking whether
the amount was less than or equal to zero, so negative and zero
amounts are rejected before the balance is calculated. It taught
me that Python will do the maths whatever the amount is. Code
might run, but that doesn't make it right.

## Next steps
- Save history after closing the app
- Add a PIN

## How I built it
I built this step by step with guidance from an AI assistant,
writing, testing and debugging the code as I learned.
