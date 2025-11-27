# Bug Report for AI_IDS Project

## Date: October 28, 2025
## Analysis Status: Complete

---

## Critical Bugs

### 1. **ids_sniffer.py - Duplicate/Misplaced Code (CRITICAL)**
**Location:** Lines 164-185 (end of file)  
**Severity:** Critical  
**Description:** There is duplicate code at the end of the file that appears to be commented-out integration code for the dashboard. This code is placed AFTER the `if __name__ == "__main__"` block, which means it would never execute. The import statements and method modifications are orphaned.

**Problem:**
```python
# At the top of ids_sniffer.py, add:
from alert_dashboard import add_ml_alert, add_signature_alert, update_status

# In check_signatures method, change:
for alert in alerts:
    # ... this code is duplicated and won't run
```

**Impact:** 
- Dashboard integration doesn't work
- Code confusion and maintenance issues
- Imports that don't execute

**Fix Required:** Remove or properly integrate the duplicate code

---

### 2. **ids_sniffer.py - Dashboard Integration Not Implemented**
**Location:** Throughout file  
**Severity:** High  
**Description:** The sniffer is supposed to integrate with the alert dashboard but the integration code is misplaced at the bottom of the file and not actually implemented in the main class.

**Impact:**
- Dashboard shows no alerts when IDS runs
- Real-time monitoring doesn't work
- System components are disconnected

**Fix Required:** Properly integrate dashboard calls into the RealtimeIDS class methods

---

### 3. **alert_dashboard.py - Missing Function Export/Incorrect Module Structure**
**Location:** Functions add_ml_alert, add_signature_alert, update_status  
**Severity:** High  
**Description:** The functions are defined in the module but the way they're being imported in ids_sniffer.py suggests they should be importable standalone functions. However, they operate on module-level globals which creates issues.

**Impact:**
- Import errors when trying to use these functions from other modules
- Thread safety issues with shared global state
- Module coupling problems

**Fix Required:** Restructure to use proper class-based or function-based design patterns

---

### 4. **alert_dashboard.py - Missing Newline**
**Location:** Line 93  
**Severity:** Low (Style)  
**Description:** Missing newline before `if __name__ == '__main__':`

**Impact:** Minor readability issue

---

## Moderate Bugs

### 5. **preprocessing_pipeline.py - Potential Label Encoding Issue**
**Location:** encode_categorical method, line ~57  
**Severity:** Medium  
**Description:** The handling of unseen labels in test data uses a map with a lambda that checks if value is in le.classes_. This could fail for edge cases or cause silent errors.

**Code:**
```python
df_test[col] = (
    df_test[col]
    .astype(str)
    .map(lambda x: x if x in le.classes_ else "unknown")
)
```

**Impact:** 
- Potential runtime errors with certain datasets
- Inconsistent encoding between train and test
- Silent failures in edge cases

**Fix Required:** Use more robust error handling or fit the encoder on combined unique values

---

### 6. **feature_extractor.py - SimplifiedTCP RTT Calculation**
**Location:** extract_features method, line ~97  
**Severity:** Low (Documented Limitation)  
**Description:** TCP RTT is hardcoded to 0 as a placeholder, which means this feature provides no value to the model.

**Code:**
```python
tcprtt = 0  # Placeholder
```

**Impact:**
- Reduced model accuracy
- One feature essentially wasted
- May affect model performance on TCP-based attacks

**Fix Required:** Implement actual RTT calculation or remove feature from model training

---

### 7. **signature_rules.py - State Tracking Not Persistent**
**Location:** Class initialization  
**Severity:** Medium  
**Description:** The port_scans and packet_rates dictionaries are reset on every instantiation. For long-running monitoring, these should persist or be cleaned periodically.

**Impact:**
- Port scan detection may miss attacks spanning multiple sessions
- Memory could grow unbounded over time
- No cleanup mechanism for old entries

**Fix Required:** Add periodic cleanup and better state management

---

## Minor Issues

### 8. **All Python Files - Inconsistent String Formatting**
**Severity:** Low (Style)  
**Description:** Mix of f-strings, .format(), and % formatting throughout codebase.

**Impact:** Reduced code consistency and readability

---

### 9. **hello.py - Unnecessary Test File**
**Location:** unsw-nb15-ids/hello.py  
**Severity:** Trivial  
**Description:** This appears to be a simple Flask test file that serves no purpose in the production system.

**Impact:** None - just clutter

---

## Recommendations

1. **Immediate Actions (Critical):**
   - Fix ids_sniffer.py duplicate code issue
   - Properly integrate dashboard with sniffer
   - Test the complete flow from packet capture to dashboard display

2. **Short-term (High Priority):**
   - Refactor alert_dashboard.py for better module design
   - Add comprehensive error handling
   - Implement proper threading and synchronization

3. **Medium-term (Enhancement):**
   - Implement actual TCP RTT calculation
   - Add state cleanup mechanisms
   - Standardize string formatting
   - Add comprehensive logging
   - Create unit tests

4. **Code Quality:**
   - Add type hints throughout
   - Create proper documentation
   - Implement configuration management
   - Add input validation

---

## Files Requiring Fixes

1. `unsw-nb15-ids/ids_sniffer.py` - CRITICAL
2. `unsw-nb15-ids/alert_dashboard.py` - HIGH
3. `unsw-nb15-ids/preprocessing_pipeline.py` - MEDIUM
4. `unsw-nb15-ids/feature_extractor.py` - LOW
5. `unsw-nb15-ids/signature_rules.py` - MEDIUM

---

## Next Steps

The following fixes will be implemented:
1. Remove duplicate code from ids_sniffer.py
2. Properly integrate dashboard into the IDS sniffer
3. Fix formatting issues
4. Improve error handling in preprocessing
5. Add state management to signature detection
