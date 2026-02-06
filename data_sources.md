# Data Sources

This chapter describes the various data sources used in the epidemic data warehouse project.

## Overview

The epidemic data warehouse integrates data from multiple authoritative sources to provide comprehensive insights into disease spread, healthcare response, and population impact.

## Primary Data Sources

### 1. World Health Organization (WHO)

- **Source**: WHO COVID-19 Dashboard
- **URL**: https://covid19.who.int/
- **Data Type**: Global case counts, deaths, testing data
- **Update Frequency**: Daily
- **Format**: CSV, JSON
- **Coverage**: 200+ countries and territories

**Key Variables**:
- Date reported
- Country/region
- New cases
- Cumulative cases
- New deaths
- Cumulative deaths

### 2. Johns Hopkins University CSSE

- **Source**: COVID-19 Data Repository
- **URL**: https://github.com/CSSEGISandData/COVID-19
- **Data Type**: Time series data for confirmed cases, deaths, and recoveries
- **Update Frequency**: Daily
- **Format**: CSV
- **Coverage**: Global (country, state/province level)

**Key Variables**:
- Province/State
- Country/Region
- Latitude/Longitude
- Date
- Confirmed cases
- Deaths
- Recovered

### 3. Our World in Data (OWID)

- **Source**: Coronavirus Pandemic Data
- **URL**: https://ourworldindata.org/coronavirus
- **Data Type**: Testing, vaccination, hospitalizations
- **Update Frequency**: Daily
- **Format**: CSV, JSON
- **Coverage**: Global

**Key Variables**:
- Total tests
- Positive rate
- Tests per case
- Vaccination data
- Hospital beds
- ICU patients

### 4. National Health Agencies

Various country-specific health agencies provide detailed regional data:

- **CDC** (United States)
- **ECDC** (European Union)
- **Public Health England**
- **National health ministries**

## Secondary Data Sources

### Demographic Data

- **Source**: United Nations Population Division
- **Data**: Population estimates, age structure, urbanization
- **URL**: https://population.un.org/

### Geographic Data

- **Source**: Natural Earth, OpenStreetMap
- **Data**: Country boundaries, administrative regions
- **Format**: Shapefiles, GeoJSON

### Socioeconomic Indicators

- **Source**: World Bank Open Data
- **Data**: GDP, healthcare expenditure, infrastructure
- **URL**: https://data.worldbank.org/

## Data Quality Considerations

### Challenges

1. **Reporting Inconsistencies**: Different countries use different case definitions
2. **Temporal Delays**: Reporting delays vary by country and date
3. **Missing Data**: Some regions have incomplete or sporadic reporting
4. **Definition Changes**: Testing criteria and case definitions evolve over time

### Quality Measures

To address these challenges, we implement:

- Data validation rules
- Missing data imputation strategies
- Outlier detection and handling
- Temporal smoothing for delayed reporting
- Metadata tracking for source and update timestamps

## Data Access Methods

### API Access

```python
# Example: WHO API access
import requests

url = "https://covid19.who.int/WHO-COVID-19-global-data.csv"
response = requests.get(url)
```

### File Downloads

Direct CSV/JSON file downloads from repositories and dashboards.

### Database Queries

For some sources, direct database connections are available through provided APIs.

## Data Update Schedule

- **Daily Updates**: 00:00 UTC for WHO and Johns Hopkins data
- **Weekly Updates**: Demographic and socioeconomic indicators
- **Monthly Updates**: Healthcare infrastructure data

## Ethical and Legal Considerations

- All data sources used are publicly available
- Data usage complies with source-specific terms of service
- Privacy is maintained (no individual-level data)
- Attribution is provided for all data sources

## References

See [References](references.md) for complete citations and links to all data sources.

---

*Next: [Extract & Load](01_extract_load.ipynb)*
