# Database Design

## Main Entities
- Properties
- Location
- Developers
- History of Price
- Scrape Jobs (date, time, etc;)
- Predictions

## Relationships

Developer
1 -> Many Properties

Location
1 -> Many Properties

Property
1 -> Many History Price

Propery
1 -> Many Predictions (due to diff time, diff amount of date and etc;)
