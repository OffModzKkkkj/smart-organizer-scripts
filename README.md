# Auto-Sort: Intelligent Organization Scripts

A collection of Python scripts designed to automate the organization of specific data types, from chaotic download folders to complex research notes.

## Scripts Included
1. **Contextual File Sorter**: Uses NLP to read file content/names and move them into categorized folders (e.g., "Invoices", "Learning", "Projects").
2. **Metadata Sanitizer**: Automatically strips EXIF data and sensitive tracking info from images and documents before sharing.
3. **Daily Log Aggregator**: Consolidates scattered notes and markdown files into a structured daily journal.
4. **Duplicate Deep-Cleaner**: Finds and removes duplicate files based on hash signatures, not just names.

## Usage
Each script can be run independently or scheduled as a cron job.
```bash
python3 contextual_sorter.py --path ~/Downloads
```
