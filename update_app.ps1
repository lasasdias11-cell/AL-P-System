$path = "c:\Users\INTEL\Documents\AL-P1\app.js"
$content = [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8)

# Check line endings
$lines = Get-Content -Path $path

# 1. Clean Section 6 & 7 replacement
# Lines 0..414 are kept
$part1 = ($lines[0..414] -join "`r`n") + "`r`n"

$replacement6and7 = @'
  // Stock inventory -> Open Settings Catalog
  const stockOpenCatalogSettingsBtn = document.getElementById('stockOpenCatalogSettingsBtn');
  if (stockOpenCatalogSettingsBtn) {
    stockOpenCatalogSettingsBtn.addEventListener('click', () => {
      openSettingsModal();
      switchSettingsTab('catalog');
    });
  }

  // Reloads view -> Open Presets
  const openPresetConfigBtn = document.getElementById('openPresetConfigBtn');
  if (openPresetConfigBtn) {
    openPresetConfigBtn.addEventListener('click', () => {
      openSettingsModal();
      switchSettingsTab('presets');
    });
  }

  // Settings Modal openers
  const openSettingsBtn = document.getElementById('openSettingsBtn');
  const mobileSettingsBtn = document.getElementById('mobileSettingsBtn');
  const closeSettingsBtn = document.getElementById('closeSettingsBtn');

  if (openSettingsBtn) openSettingsBtn.addEventListener('click', openSettingsModal);
  if (mobileSettingsBtn) mobileSettingsBtn.addEventListener('click', openSettingsModal);
  if (closeSettingsBtn) closeSettingsBtn.addEventListener('click', closeSettingsModal);

  // Settings Sub-Tabs
  document.querySelectorAll('[data-settings-tab]').forEach(tabBtn => {
    tabBtn.addEventListener('click', () => {
      switchSettingsTab(tabBtn.getAttribute('data-settings-tab'));
    });
  });

  // Modal Backdrop Click
  const settingsModal = document.getElementById('settingsModal');
  if (settingsModal) {
    settingsModal.addEventListener('click', (e) => {
      if (e.target === settingsModal) closeSettingsModal();
    });
  }
}

export function openSettingsModal() {
  const modal = document.getElementById('settingsModal');
  if (modal) {
    modal.classList.remove('hidden');
    updateBackupStatusDisplay();
  }
}

export function closeSettingsModal() {
  const modal = document.getElementById('settingsModal');
  if (modal) modal.classList.add('hidden');
}

export function switchSettingsTab(tabId) {
  const validTabs = ['catalog', 'presets', 'rates', 'backup', 'themes', 'security', 'developer'];
  if (!validTabs.includes(tabId)) tabId = 'catalog';

  document.querySelectorAll('.settings-panel').forEach(p => p.classList.add('hidden'));
  document.querySelectorAll('[data-settings-tab]').forEach(b => {
    b.className = 'settings-tab-btn px-2.5 py-1 rounded-md border theme-border transition whitespace-nowrap font-rounded';
  });

  const targetPanel = document.getElementById(`settingsPanel${tabId.charAt(0).toUpperCase() + tabId.slice(1)}`);
  const targetBtn = document.querySelector(`[data-settings-tab="${tabId}"]`);

  if (targetPanel) targetPanel.classList.remove('hidden');
  if (targetBtn) {
    targetBtn.className = 'settings-tab-btn active px-2.5 py-1 rounded-md border theme-border transition whitespace-nowrap theme-bg-accent text-white font-bold font-rounded shadow-sm';
  }

  if (tabId === 'catalog') {
    renderCatalogTable();
  } else if (tabId === 'backup') {
    updateBackupStatusDisplay();
  }
}

// =============================================================================
// 7. UNIVERSAL GLOBAL SEARCH ENGINE (Requirement 2.3 & V5.1 Expandable Motion)
// =============================================================================

function initGlobalSearch() {
  const input = document.getElementById('globalSearchInput');
  const results = document.getElementById('globalSearchResults');
  const toggleBtn = document.getElementById('headerSearchToggleBtn');
  const closeBtn = document.getElementById('searchCloseBtn');
  const header = document.getElementById('mainHeader');
  const searchIconOpen = document.getElementById('searchIconOpen');
  const searchIconClose = document.getElementById('searchIconClose');
  const headerSearchWrapper = document.getElementById('headerSearchWrapper');

  // Open search
  function openSearch() {
    if (!header) return;
    header.classList.add('search-active');
    if (searchIconOpen) searchIconOpen.classList.add('hidden');
    if (searchIconClose) searchIconClose.classList.remove('hidden');
    if (input) {
      input.focus();
      input.select();
      if (input.value.trim() && results) {
        performSearch(input.value.trim().toLowerCase(), results);
      }
    }
  }

  // Close search
  function closeSearch() {
    if (!header) return;
    header.classList.remove('search-active');
    if (searchIconOpen) searchIconOpen.classList.remove('hidden');
    if (searchIconClose) searchIconClose.classList.add('hidden');
    if (results) {
      results.classList.add('hidden');
      results.innerHTML = '';
    }
  }

  // Toggle button click
  if (toggleBtn) {
    toggleBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      if (header && header.classList.contains('search-active')) {
        closeSearch();
      } else {
        openSearch();
      }
    });
  }

  // Close button inside search box
  if (closeBtn) {
    closeBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      closeSearch();
    });
  }

  // Keyboard shortcuts: Ctrl+K or '/' to open, Escape to close
  window.addEventListener('keydown', (e) => {
    if ((e.ctrlKey && e.key.toLowerCase() === 'k') || (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA')) {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape') {
      closeSearch();
    }
  });

  // Search field logic
  if (input && results) {
    input.addEventListener('input', () => {
      const queryStr = input.value.trim().toLowerCase();
      if (!queryStr) {
        results.classList.add('hidden');
        results.innerHTML = '';
        return;
      }
      performSearch(queryStr, results);
    });

    input.addEventListener('focus', () => {
      const queryStr = input.value.trim().toLowerCase();
      if (queryStr) performSearch(queryStr, results);
    });
  }

  // Click outside to close results and collapse search bar if empty
  document.addEventListener('click', (e) => {
    if (results && !results.contains(e.target) && e.target !== input) {
      results.classList.add('hidden');
    }
    if (headerSearchWrapper && !headerSearchWrapper.contains(e.target) && header && header.classList.contains('search-active')) {
      closeSearch();
    }
  });
'@

# Part 2 is performSearch (lines 746..930 in original, let's locate exact range)
Write-Output "Part 1 lines: $($lines[0..414].Length)"
