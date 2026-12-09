# Understanding Art Institutions: The Metropolitan Museum of Art and the Art Institute of Chicago

## Contributors
* Erin Farraday
* Livia Lin
* Carlee White
* Tiffany Chang

## Summary
The goal of our project was to construct a unified database combining open-access datasets from the Art Institute of Chicago (AIC) and The Metropolitan Museum of Art (The Met) in New York, with an artist dataset including artists who have artworks in both the Art Institute and The Met. The motivation behind this project was to explore how two major cultural institutions represent artists, historical periods, and artistic movements through their collections, and how differences in their collection metadata can reveal distinct patterns of historical representation. Although both museums maintain extensive artwork collections, they use different metadata structures, classification systems, and documentation practices. By integrating these datasets, we aimed to create a common foundation for comparing their collections and identifying differences in how institutions represent artists and artworks.

Our project focused on three research questions: 

1) How does the distribution of artworks across historical periods differ between the two museums? 
2) How does the representation of prominent artists differ based on the number of artworks attributed to each artist? 
3) How does the distribution of artistic mediums, such as painting, sculpture, and photography, vary across the institutions? 

Together, these questions allowed us to examine collection composition from multiple perspectives, including historical representation, individual artist prominence, artistic classification, and acquisition practices.

To investigate these questions, we collected artwork metadata from the Art Institute of Chicago and The Met, as well as artist information from Getty. The Art Institute of Chicago dataset was obtained from its GitHub repository as a JSON file containing artwork records, including titles, reference numbers, departments, and artist names. The MET dataset was obtained from its GitHub repository as a CSV file containing more than 470,000 artwork records and additional metadata. Finally, we incorporate the Getty dataset which contains structured artist information like names, biographies, nationalities, and artist classification. During the extraction and cleaning phase, unstructured fields will be processed, such as standardizing dates and creating schemas that can be used for querying across all collections. To combine these distinct datasets, record linkage and record fusion will be used between the Art Institute and artists datasets, and The Met and artists datasets. The additional information the artist dataset provides will aid and provide more accurate analysis for both The Met and the Art Institute of Chicago, resulting in a better understanding of our research questions.

Following data cleaning, comparative analysis will evaluate the institutional collection patterns. Examples that the analysis will track are museum acquisition trends and representation patterns for prominent artists across the institutions, highlighting differences in how major cultural institutions document and honor legendary artists. This step will answer the three questions above regarding the distribution across time periods, prominent artists, and artistic mediums. By examining artists, time periods, and medium information from two different institutions, our project provides a basis to understand how museum collections differ in representation and documentation of artists. This report will outline the data profile of our datasets and data quality assessment, go over our data cleaning, report our findings, future work, challenges, and reproduction steps.


## Data Profile
Our project uses three datasets to examine differences in artwork collections and artist representation between the Art Institute of Chicago (AIC) and The Metropolitan Museum of Art (The Met). The datasets include artwork records from both museums and artist information from the Getty Union List of Artist Names. The AIC and Met datasets primarily focus on individual artworks, while Getty ULAN provides standardized information about artists. Combining these sources allows us to connect individual artists with their artwork records and conduct comparative analysis of the two museums’ collections. Each dataset provides different types of information and has distinct structural characteristics, metadata conventions, and limitations. 

### 1. Art Institute of Chicago Dataset
Source: https://github.com/art-institute-of-chicago/api-data

Specific File: https://github.com/art-institute-of-chicago/api-data/blob/main/getting-started/allArtworks.jsonl
	
The Art Institute of Chicago provides multiple options for downloading its data, and we chose to use a pre-prepared JSONL file containing records for every artwork in its collection, although with a limited number of features about each piece. The dataset includes artwork title, main reference numbers, departments, and artist titles. JSONL is a structured format where each line represents an individual JSON object, allowing the records to be imported and processed using Python. 
	
One important characteristic of this dataset is its Main Reference Number field, which comprises the artwork’s accession year, a period, and a number that uniquely identifies the piece. We use this field to extract accession years during the data cleaning process. This was performed in Python and first documented in [Data-Cleaning-Record-Linkage.ipynb](Code/Data-Cleaning-Record-Linkage.ipynb), We also standardized artist names by removing punctuation that could interfere with record linkage across the three datasets.
	
Although the selected dataset contains all of the museum’s artworks, its limited number of attributes restricts the amount of information available for analysis. The title, artist name, department, and accession years variables still provide important information for comparing museum collections though. The AIC dataset supports our research questions by providing artwork and artist information that can be used to examine artist representation and acquisition patterns. Its accession years are particularly relevant to our investigation of whether artworks were acquired during or after an artist’s lifetime. 
	
Regarding licensing, the data in the AIC repository may have varying licenses depending on the data type and source. Therefore, we must consider the applicable licensing conditions and provide appropriate attribution when using the information.

### 2. Metropolitan Museum of Art Dataset
Source: https://github.com/metmuseum/openaccess

Specific File: https://github.com/metmuseum/openaccess/blob/master/MetObjects.csv

The Metropolitan Museum of Art provides an open-dataset that contains information about more than 470,000 pieces of art in its collection. We acquired the dataset as a CSV file, where each row represents an artwork and each column represents an attribute of that artwork. This dataset contains a much wider range of attributes than the Art Institute of Chicago dataset. It includes artwork titles, object numbers, departments, artist names, mediums, dimensions, and artwork classifications. The attributes contain categorical variables that describe different elements of the artworks, as well as numerical and textual data.

Object ID is a unique identifier of individual artwork records and Object Number contains important information such as the artwork’s accession year. The Met dataset provides a separate Accession Year field, which differs from the Art Institute of Chicago dataset. There were some missing values and inconsistencies in this field, which we cleaned and processed using OpenRefine. We also removed unnecessary columns and standardized relevant attributes. We have stored the cleaned dataset in our GitHub repository as [Cleaned-Met-Objects.csv](Data/imports/Cleaned-Met-Objects.csv), and the cleaning operations are documented in [met-OpenRefine-history.json](Data/imports/met-OpenRefine-history.json).

This dataset supports our research questions because it provides important information about historical periods, artist representation, artistic mediums, and patterns of acquisition. The Artist Display Name field also provides a common attribute that allows us to link the artist records to the artist information that exists within the Getty ULAN dataset. There are a few differences in naming conventions, the completeness of metadata, and the classification systems in the Met and Chicago datasets, which creates some limitations when comparing the collections. 

The Met’s open-access dataset is released under the Creative Commons Zero designation, which allows the data within to be reused, modified, and distributed, and it is not restricted in these ways under copyright. Attribution is not required under CC0, but we identify and cite The Met as the original provider of data. This allows us to maintain transparency and document the provenance of our data.

### 3. Getty Union List of Artist Names (ULAN) Dataset
Source: https://data.getty.edu/

Specific Query: No longer available, but result here: [Artists.csv](Data/imports/Artists.csv)
	
The Getty Union List of Artist Names (ULAN) is a structured vocabulary that gives standardized identifying information about artists. This dataset was acquired by using a predefined query that was available on the Getty vocabularies website, and as a CSV file. Their website and databases were migrated to a new platform during the duration of this project, so the pre-made query no longer exists. However, the originally downloaded dataset is stored in our GitHub as [Artists.csv](Data/imports/Artists.csv). It contains 5 attributes: artist identifier, name, biography, nationality, and record type. This dataset was also pulled in to OpenRefine for cleaning, as well as extraction of birth and death years of the artists. The resulting dataset is available as [Cleaned-Artists.csv](Data/imports/Cleaned-Artists.csv), and the corresponding OpenRefine history as [artists-OpenRefine-history.json](Data/imports/artists-OpenRefine-history.json). This dataset contains artist-level information, unlike the Chicago and Met datasets. 
	
This dataset is characterized by its standardized representation of various artist identities. The name field provides a common attribute that allows us to link records across the 3 datasets and the ULAN identifiers make the individual artists distinguishable. There were some differences in naming conventions, punctuation, and spelling, which made the record linkage process a bit more complicated. There was also some biographical information that was stored as textual data which meant that some extra processing was necessary to extract some information like artists’ birth and death years. One limitation with this data is that not every artist has these values available, and there is no difference between a missing value in the death column, and an artist who is currently alive. 
	
This dataset works well with the Chicago and Met datasets because it gives us more information on the artists whose works are in their collections. This information is important because it helps us answer our research questions about artist representation and whether or not artworks were acquired during a certain artist’s lifetime. Another limitation is that there is not a matching record in the Getty dataset for every artist represented in the museum collections.
	
The Getty ULAN dataset is released under the Open Data Commons Attribution License, which allows use, modification, and redistribution of the data. It does require that proper attribution is given to the original source. In this project, we acknowledge that Getty is the original data provider and we’ve documented the source of the dataset to maintain transparency, reproducibility, and ethical data handling. 

### 4. Data Science Lifecycle and FAIR Principles

To begin, we identified our data needs based on the research questions that we wanted to answer. Throughout the data discovery and acquisition stage, we pinpointed 3 complementary datasets. We then evaluated whether they were suitable in terms of relevance, accessibility, quality, and if they were useful for comparative analysis. Data cleaning operations were performed to address any missing values, formatting inconsistencies, and naming convention differences. After that, we used schema integration and record linkage to combine the artwork records with artist-level information to allow us to perform comparative analysis of the 2 museums.

Our process was iterative, rather than linear. When inconsistencies were encountered in The Met’s accession year data, we changed our original Python-based approach to OpenRefine.

We incorporated FAIR principles throughout the data science lifecycle. We documented our data sources, organized our project files in GitHub, standardized attributes across the different datasets, and made sure that our code and cleaning operations were preserved. This makes our project transparent, reproducible, and accessible for any research in the future.

## Data Quality
Datasets were evaluated based on the four dimensions of data quality: accuracy, completeness, consistency, and timeliness. By assessing these different dimensions, we were able to determine which cleaning operations were necessary and whether datasets were adequate for integration and analysis. Due to the fact that we used OpenRefine, data quality and cleaning were more fluid and were completed simultaneously, so we did not necessarily document every assessment individually. The OpenRefine operations are located in the exported JSON history files, available at [met-OpenRefine-history.json](Data/imports/met-OpenRefine-history.json) and [artists-OpenRefine-history.json](Data/imports/artists-OpenRefine-history.json).

### Pre-Integration Data Quality Assessment 

**Accuracy:** Some accession years in The Met dataset were greater than 2026, which is not possible. To fill in any missing values, we pulled information from the Credit Line and Object Number attributes. In the Getty dataset, artist birth and death years had varying formats and were textual. We converted birth and death years into numerical values, and checked the age of death for any artists who had both values available. Anyone whose calculated age at death was either greater than 120 or negative was flagged to be checked by hand. These errors were largely caused by data entry errors, which raises some overall data quality concerns for records that might not have been caught by these checks.

**Completeness:** We specifically checked the datasets for null values. In The Met dataset a number of records were missing accession years and a lot of them did not have titles. For records where titles of artworks were missing, we filled in the field with the corresponding Object Name. As mentioned earlier, missing Accession Year values were pulled from the Credit Line and Object Number attributes where possible. It was difficult to get the artists’ birth and death years from the Getty dataset because of differences in formatting. Some of the biographies only stated when the artist was active, and not when they were actually born or passed. 

**Consistency:** Some inconsistencies in artist naming conventions, accession year formats, and schemas were identified. In the Getty dataset, artist names were often recorded in last-name-first format and the museum datasets’ formats typically listed first names first. Differences like this needed to be standardized before record linkage, integration, and ultimately analysis. We standardized accession years in The Met dataset and birth and death years in the Getty dataset into numerical values. We also added a Basic Nationality column, by taking only the non-parenthesized portion of the Nationality column. 

**Timeliness:** Our selected datasets do not contain record-level modification dates consistently, so we can’t be sure of exact timeliness. Our findings in this project only reflect the metadata available at acquisition. Historical artist and artwork information is up to date, but museums continuously add new artworks and update the metadata that exists right now.

### Post-Integration Data Quality Assessment

**Accuracy:** Doing data quality assessments allowed us to catch an error in the code which was removing exact duplicates of artist names from The Met’s integrated dataset. We found and resolved the issue, and checked again with a few prominent artists. Accession Year and birth/death dates are all stored as numbers, and are before 2026.

**Completeness:** As not every art piece has an attributed artist, and not every artist has a corresponding Getty page, there was some data loss while fusing our datasets, since we kept only matches. The reason for this is that we decided that we wanted to focus on artists with known biographical data. Some of this data loss may be addressable with additional artist data sources, or improved blocking, which will be addressed in [Future Work](#future-work) and [Challenges](#challenges).

**Consistency:** We checked that columns pulled from both The Met and AIC matched in the fused datasets, to ensure that the data available for analysis we had from each museum was the same. 

**Timeliness:** After integration, the timeliness of this data remains the same. It only shows the information that was available at acquisition and fully depends on how current the original source is.

## Data Cleaning

After cleaning the datasets, we fused the institutions' datasets with a dataset providing more information about artists. The datasets were preprocessed to include the columns we desired; then, using record linkage, the datasets were linked on the cleaned artist names column. Lastly, the art institutions datasets were both fused with the artists dataset matching their title, reference number, department, accession year, and artist information. The resulting datasets are used to answer our questions in the findings section. 

Initial data cleaning on The Met and Artists datasets was performed in OpenRefine, as there were many varying formats to extract information from. The Met was majorly pared down from over 50 variables into the 6 that matched the AIC dataset. These resulting columns were:

| Variable Description | Art Institute of Chicago | The Met |
| -------------------- | ------------------------ | ------- | 
| Dataset ID | id | Object ID | 
| Museum ID  | main_reference_number | Object Number |
| Title | title | Clean_Title (Title) | 
| Department | department_title | Department | 
| Artist Name | artist_title | Artist Display Name | 
| Accession Year | cleanAY | AY_Clean (Original_AccessionYear) |

The Museum ID was often comprised of Accession Year and a unique identifier, which was the main extraction source of Accession Year. The parenthetical values in The Met column are also source columns, which were kept for reference.  

The process to achieve these columns for Chicago was easy, as the first 5 variables came with the dataset. The only cleaning needed was to extract the Accession Year from the Museum ID, and remove any values that were prior to the museum’s existence, as there were a few values that did not follow the expected format and started with non-year numbers. This was performed in python, and is available as [ChicagoCleaning.py](scripts/ChicagoCleaning.py).

The Met was a more complicated process, with the initial dataset available on [the Met's GitHub](https://github.com/metmuseum/openaccess/blob/master/MetObjects.csv), and cleaning performed in OpenRefine, with the history being stored [met-OpenRefine-history.json](Data/imports/met-OpenRefine-history.json). The columns were first pared down to relevant columns, and then extraction of Accession Year was performed. The starting point was the Accession Year column (stored in the exported dataset as Original_AccessionYear). Any values greater than 2026 were removed, and then extraction from other columns was performed. The main source was the Object Number, whose first number was often the Accession Year. In cases where this was not true (such as values of “X”, “2”, or another non-numeric value), the Credit Line variable (removed before export) was checked, as it sometimes contained the date sold/gifted. The resulting dataset is available as [Cleaned-Met-Objects.csv](Data/imports/Cleaned-Met-Objects.csv)

A separate process was cleaning the Artists dataset. Although the source dataset is no longer easily accessible on their website, it is available in our GitHub as [Artists.csv](Data/imports/Artists.csv). Cleaning was performed in OpenRefine, with history available in [met-OpenRefine-history.json](Data/imports/met-OpenRefine-history.json). The main goal was extraction of the artist's birth and death years. This was done from the bio column, which holds various basic information about the artist. The main struggle was that not all artists had birth and death dates, and some artists had other dates, such as when they were “active” or “flourishing”. This meant that I had to carefully extract only the birth and death dates, and avoid these other values. After extracting the years, I checked that the calculated age at death was reasonable for records which had both available. I hand-checked any negative values and values over 120, and found that most were data entry errors. This raises concerns of data quality that were not caught by these checks, which will be addressed in the [Future Work section](#future-work). The resulting dataset was saved as [Cleaned-Artists.csv](Data/imports/Cleaned-Artists.csv). 

After cleaning the datasets, we fused the institutions' datasets with the Artists dataset. As described above, the datasets were preprocessed to include the columns we desired; then, using record linkage, the datasets were linked on the cleaned artist names column. The records were blocked on the first three letters of the cleaned name, and the first three letters of the last word of the cleaned name. We added the second blocking key after the Met's dataset had an extremely long runtime, and will address the limitations this caused in the [Future Work section](#future-work). The resulting datasets are used to answer our questions in the findings section below.

## Findings
#### 1. How does the distribution of artworks across various historical periods differ from museum to museum? ####
![A bar chart showing the distribution of artworks across historical periods.](/results/historicalperiodbreakdown.png)

The visualization shows that both the Met and the Art Institute of Chicago have similar distributions of artists across historical periods. For both museums, a large proportion of artists falls within the 19th century, which is approximately 20.9% for The Met and 16.3% at the Art Institute of Chicago. The Early Modern period also has a relatively similar representation, which is around 15% for The Met and 12.2% for the Art Institute of Chicago. However, the Early 20th century shows a bigger difference, with The Met having a higher proportion of artists (approximately 24.5%) compared to the Art Institute of Chicago (17.7%). In contrast, the Art Institute of Chicago has a higher proportion of contemporary artists (approximately 20.8%) than The Met (9.8%). Both museums have very few artists in the Medieval period and before. Overall, the results suggest that there are similar artist distributions in general but the Art Institute of Chicago has a somewhat stronger representation of more recent artists. A limitation is that these results are based on artists’ birth and death years rather than the creation dates of individual artworks.

A tabular version of this visualization is available in [question1_results.txt](results/question1_results.txt). The code to obtain these results is available as [question1.py](scripts/question1.py), which was adapted from the originally written code in [Question1.ipynb](Code/Question1.ipynb). 

#### 2. How does the representation of prominent artists differ across the museums based on the number of artworks that are attributed to each artist?
![A bar chart showing the top 10 artists by total artworks, stratified across The Met and the Art Institute of Chicago.](/results/topartists.png)

This first visualization shows the top ten artists by total artworks (across both museums), and where their artworks are located. Walker Evans has a staggering 7652 artworks at The Met alone, and leads this metric by far. Part of the reason he has so many pieces is that he was a photographer, and a significant portion of his catalogue was shot while working for the federal government[^1]. Outside of Walker Evans, we can see that the other top artists tend to have pieces present at both museums, and neither museum seems to have a monopoly over in this ranking. One point of interest is that the artists with the most pieces are not necessarily the most well known. For example, Claude Monet has only 88 pieces across The Met and the AIC, 41 and 47 pieces respectively, landing only as the artist with the 240th-most pieces. 

[^1]: Information about Walker Evans from here: https://www.metmuseum.org/essays/walker-evans-1903-1975 

![A bar chart showing the percent of artists by number of pieces at the museums, integers from 1-10 and grouped for 11+.](/results/piecesperartist.png)

Next, we inspected how many pieces most artists had. We find out that at both museums, over 40% of artists represented have only one artwork. Overall, both museums have a similarly shaped distribution, but the AIC tends to have more pieces per artist. This can most easily be seen in the difference for one piece, and 11+ pieces. The cutoff of “11+” was decided by where the percentage at both The Met and AIC dropped below one, and it ended up segmenting nicely at 10. The Met has ~12% of artists having more than 10 pieces, whereas the AIC has ~15%. 

A tabular version of these two visualizations is available in [question2_results.txt](/results/question2_results.txt). The code to obtain these results is available as [question2.py](scripts/question2.py), which was adapted from the originally written code in [Question2.ipynb](Code/Question2.ipynb). 

#### 3. How does the distribution of artistic mediums, such as painting, sculpture, and photography vary across the institutions?
![A bar chart showing the distribution of mediums by art institution.](/results/mediumbreakdown.png)

At both The Met and the Art Institute of Chicago, paintings are the most prominent medium, accounting for 42.97% and 47.44% of the artworks, respectively. The second most popular art medium is prints and engravings, taking up 27.04% of The Met and 34.70% of the Art Institute. Similarly, the two both have decorative arts as the medium least featured at their institutions, with 7.56% of artworks for The Met and 3.44% of artworks at the Art Institute of Chicago. Where the two institutions differ is in the proportions of sculpture. The Art Institute of Chicago consists of 12.41% sculpture, while The Met's sculpture proportions are 7.65%. This solidifies the Art Institute of Chicago as an institution that is focused on paintings, sculptures, photography, and engraving. However, The Met contains a greater number of artworks overall and has a larger percentage of decorative arts, with more dispersed proportions. Overall, both institutions are painting-forward, while holding a greater number of prints, engravings, and etchings than the rest of the featured mediums.

A tabular version of this visualization is available at [question3_results.txt](results/question3_results.txt). The code to obtain these results is available as [question3.py](scripts/question3.py), which was adapted from the originally written code in [Question2.ipynb](Code/Question2.ipynb). 

## Future Work
Throughout this project, we learn that integrating datasets from multiple sources requires considering different structures, consistency, and different organizations. Although the sources we used (the Art Institute of Chicago and the Metropolitan Museum of Art both provide open access collection data, their datasets contain different fields and formats. Working and analyzing these sources helped us understand the importance of identifying differing attributes and standardizing information before trying to combine records. We also gained practical experience using record linkage techniques to create a more unified dataset.

An important lesson we learned is the value of standardizing information. As mentioned before, we utilized different datasets within our project, naturally leading to many differences that we had to unify before the data could be analyzed. Thus, learning to standardize data led to consistent, easy-to-use data that allowed us to connect different records for additional information. 
	
There are several ways that this project could be continued in the future. First, the artist matching process could be improved by adding additional identifiers that would provide a stronger basis for identifying artists across collections. We initially blocked our data using only the first 3 letters of the standardized name, but due to runtime (and knowing that graders have to run our code), we added a second block on the first three letters of the last word in the standardized name. This reduced runtime to a much more reasonable period, but did lose some matches. In the future, a better blocking system (or just removing the secondary block) could improve data quality.

Future work could also include a manual review of uncertain matches to improve the reliability of the combined dataset. This would allow for an improved efficiency and accuracy to the matches. Second, future research could expand and include more museums and cultural institutions (or just more data in general). Including more collections would provide a broader perspective on how different institutions represent artists throughout historical periods, nationalities, and artistic practices. Our project currently only uses a small amount of data sources, and expanding that could potentially bring insightful results that could be used as a better representation of the bigger population.

Another place more data could be beneficial would be in the Artists dataset from Getty. During data cleaning we found some issues in accuracy, which we believe to have largely been caused from data entry errors. Many of these were manually caught during our process, but a secondary validation source, such as WikiData, could be beneficial, and may fill in both missing values in our current Artists dataset, as well as possibly provide additional artists.
	
Another potential path in future research is that we could figure out a standard way to replace or handle missing values. It’s generally normal for missing values to be present in datasets and the amount would only increase if more data is incorporated into the research. Having a suitable, consistent way to handle the missing information could be important in ensuring that the data remains unbiased. Since we only consider two institutions in this research, there isn’t much of an issue regarding this aspect, however, future improvements in this area could be a good overall development. 
	
Future work could also focus on continuing the consistency of our current reproducibility and accessibility. While our project does provide sufficient documentation to allow reproducibility, it would be important to continue documenting if this research is to be expanded in the future. Detailed documentation of new data acquisition, cleaning, how record linkage would be modified would allow others to understand and repeat the process. Preserving the original datasets alongside cleaned versions would make it easier to track modifications and verify results. 
	
Overall, this project provided valuable experience working with real world museum datasets and demonstrated how data integration can support analysis. By combining these datasets, we were able to create a more connected view of artists represented across institutions. Future improvements in artist matching, missing data handling, data reproducibility could make the integrated data more comprehensive for detailed research into museum collections.

## Challenges
A challenge we encountered was that the data was a lot messier than expected. In the Met’s database there were about 4000 missing values (0.82%) in the Accession Year column. This is a fairly small proportion, but we expected cleaning to be easy using the Object Number, which we expected to have the Accession Year at the beginning. However, a lot of the Object Numbers deviated from the expected forms. We were able to pull some additional Accession Years from the Credit Line information, which credited the source who gave the object to the museum. We tried to clean this in python initially, but pivoted to using OpenRefine when we realized it was more complex than we thought.

The cleaning was made more difficult by a lower data quality than we were expecting in both datasets. We were expecting the data to be very standard since the sources (The Art Institute and The Met) are both very esteemed institutions, but there were many deviations within it.

Another challenge that we encountered was that each dataset had a different structure and different attributes. The Met dataset contained vast metadata about individual artworks, but the Art Institute of Chicago dataset had more limited attributes. Because of this, it was harder to compare certain characteristics directly between the 2 museums. Since not all information available in one was available in the other, we had to decide which attributes could be compared meaningfully. It was also important to take into consideration how these limitations could potentially affect our research questions.

There were some inconsistencies in the way that artist names were recorded across the 3 datasets including differences in punctuation, formatting and naming conventions. Some of these inconsistencies were addressed by standardizing artist names, however, if we were to match records based solely on names, there was a possibility that different artists would be incorrectly linked or valid matches would not be identified. Data cleaning is extremely important prior to any integration being done for this reason.

We also encountered some challenges presented by the fact that there were differences in size, scope, and the collecting processes across the different museums. If there was a greater number of artworks contributed by a certain artist in one museum, it does not automatically mean that this specific artist was more significant to that museum. It is important to recognize that these discrepancies may reflect acquisition histories or variations in the completeness of metadata.

Runtime proved a large struggle during the testing of our code. Blocking was employed, and was expanded to two keys in order to reduce runtime to a reasonable time. This lost some matched pairs, but we felt it was worth it for the experience, rather than having an almost 20-minute runtime anytime we needed to edit or test something. 

## Reproducing
### GitHub Structure
```
Code/ 		# storage of initial code, work done here
Data/		# holds data created from running scripts that is not the final product
	imports 	# holds original and OpenRefine-cleaned version of the data
results/	# generated data, figures, fused datasets
scripts/	# code ready to run, transferred from Code
```

Imported data are preserved in `Data/imports`, and are not edited in python. Cleaning, checking, and analysis are performed by scripts in `scripts/` with outputs written to `Data/` or `results/`. This separation makes sure that certain folders are kept safe from possible editing. 

### Imports and Cleaning
The initial download of the Artists dataset is no longer available, but the original file is available as [Artists.csv](Data/imports/Artists.csv). This was then processed in OpenRefine with history [artists-OpenRefine-history.json](Data/imports/artists-OpenRefine-history.json), and output [Cleaned-Artists.csv](Data/imports/Cleaned-Artists.csv).

The Met’s dataset was downloaded from [their GitHub](https://github.com/metmuseum/openaccess/blob/master/MetObjects.csv), then processed in OpenRefine with history [met-OpenRefine-history.json](Data/imports/met-OpenRefine-history.json) and output [Cleaned-Met-Objects.csv](Data/imports/Cleaned-Met-Objects.csv). 

The Art Institute’s was downloaded from [their GitHub](https://github.com/art-institute-of-chicago/api-data/blob/main/getting-started/allArtworks.jsonl) as a .jsonl file. 

We check the hashes of the files at three points: import, cleaning, and fusing. The code for these can be found in [hashing.py](scripts/hashing.py), [checkimports.py](scripts/checkimports.py), [ChicagoCleaning.py](scripts/ChicagoCleaning.py), and [checkfused.py](scripts/checkfused.py). 

### Snakemake
The snakemake file is available at [Snakefile](Snakefile), and contains a runall rule as the first rule. If needed there is [requirements.txt](requirements.txt). 

The outputs include cleaned data, fused data, tabular forms of our analysis, charts from our analysis, and information on the hashing. 

### Instructions for Reproduction
#### Step 1: Clone the Repository
```bash
git clone https://github.com/livialin1/LECT_IS477.git
cd LECT_IS477
```

#### Step 2: Set up the Python Environment
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Step 3: Check Files
Check that `LECT_IS477/` contains (at minimum) the following files:
```
Snakefile
requirements.txt
```

Check that `Data/imports/` contains (at minimum) the following files:
```
AIofChicago.jsonl
Artists.csv
Cleaned-Artists.csv
Cleaned-Met-Objects.csv
```

Check that `scripts/` contains the following files:
```
ChicagoCleaning.py
checkfused.py
checkimports.py
hashing.py
question1.py
question2.py
question3.py
record_fusion.py
```

#### Step 4: Run Snakefile
Run the "runall" rule in the Snakefile:
```bash
! snakemake --cores 1
```

#### Step 5: Verify Outputs
After running, confirm the following files exist:
```
Data/Cleaned-Chicago.csv
results/chicago_fused.csv
results/chicagohash.txt
results/fusedhashes.txt
results/historicalperiodbreakdown.png
results/importshashes.txt
results/mediumbreakdown.png
results/met_fused.csv
results/piecesperartist.png
results/question1_results.txt
results/question2_results.txt
results/question3_results.txt
results/topartists.png
```

## References
The Metropolitan Museum of Art Dataset: https://github.com/metmuseum 

The Art Institute of Chicago Dataset: https://github.com/art-institute-of-chicago/api-data

Artists dataset: https://vocab.getty.edu/

OpenRefine software: https://openrefine.org

## Licensing
### Code Licensing
This project's code is released under the MIT License. See [LICENSE](LICENSE).

### Data Licensing
#### The Met

- Source: The Metropolitan Museum of Art
- License: Creative Commons Zero v1.0 Universal
- Terms: Available for commercial use, modification, distribution, and private use
- Citation: The Metropolitan Museum of Art's CC0 select datasets

#### The Art Institute of Chicago

- Source: The Art Institute of Chicago
- License: 
	- Creative Commons Zero (CC0) 1.0
	- the Terms and Conditions of artic.edu
- Terms:  
  - Available for commercial use, modification, distribution, and private use
  - the Terms and Conditions of artic.edu
- Attribution: The Art Institute of Chicago

#### Getty Artists (ULAN)

 - Source: Getty Vocabularies
 - License: CC0
 - Terms: "This dataset is available under CC0: you can use this data however you like without asking for permission."[^2]
 - Attribution: Contains information from the Getty Vocabularies or Art & Architecture Thesaurus (AAT), Getty Thesaurus of Geographic Names (TGN), Union List of Artist Names (ULAN), which is made available under CC0, consulted 11/17/2026.

[^2]: Quoted from here: https://data.getty.edu/vocabularies/docs/#licensing

### Third-Party Software
- OpenRefine: BSD 3-Clause "New" or "Revised" License
- pandas: BSD 3-Clause "New" or "Revised" License
- recordlinkage: BSD 3-Clause "New" or "Revised" License
- numpy: modified BSD license [^3]
- seaborn: BSD 3-Clause "New" or "Revised" License
- matplotlib: PSF License [^4]
- hashlib: BSD 3-Clause License
- jupyter: 3-Clause BSD License

[^3]: Details here: https://github.com/numpy/numpy/blob/main/LICENSE.txt
[^4]: Details here: https://matplotlib.org/stable/project/license.html
