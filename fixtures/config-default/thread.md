# Earlier turn

User: What is the default of FEATURE_EXPORT when the environment variable is unset?

Assistant: `settings.py` sets `FEATURE_EXPORT = os.environ.get("FEATURE_EXPORT", "false")`. When the variable is unset, the default is false, and `export_enabled()` returns false.
