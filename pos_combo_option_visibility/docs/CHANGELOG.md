# Changelog

## 17.0.2.0.1
- Warn once per combo when every option is unavailable, instead of on every
  render of the popup.
- Apps icon and description page.
- Technical guide, unit tests and CI.

## 17.0.2.0.0
- Fail open: any error in the filter returns the unfiltered list.
- Per-option logging off by default (`VERBOSE` constant).
- Kill switch field on `pos.config` removed: the module has no configuration.

## 17.0.1.0.0
- First version: the combo option selector requires `available_in_pos`, like
  `PosDB.shouldAddProduct`. Never empties a combo.
