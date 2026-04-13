import os
import re

css_fix = """
<!-- MOBILE LAYOUT FIXES (Injected) -->
<style id="mobile-layout-fix">
  /* Global Overflow Fix */
  html, body {
    overflow-x: hidden !important;
    max-width: 100vw !important;
  }
  .elementor-section-wrap, main, .elementor-widget-wrap, .elementor-container, .e-con {
    overflow-x: hidden !important;
    max-width: 100vw !important;
    box-sizing: border-box !important;
  }
  
  /* Elementor Mobile Structure Fix (<= 768px) */
  @media (max-width: 768px) {
    .elementor-container, .elementor-row, .elementor-column, .elementor-widget-wrap, .e-con, .e-con-inner {
      flex-direction: column !important;
      width: 100% !important;
      max-width: 100vw !important;
      display: flex !important;
      box-sizing: border-box !important;
      align-items: center !important;
    }
    
    /* Reset extreme negative margins or paddings that push off-screen */
    .elementor-element, .elementor-section, .elementor-column, .elementor-widget {
      margin-left: 0 !important;
      margin-right: 0 !important;
      max-width: 100vw !important;
      box-sizing: border-box !important;
    }

    /* Images/Media Fix */
    img, video, iframe {
      max-width: 100% !important;
      height: auto !important;
      object-fit: contain !important;
    }
  }
</style>
"""

viewport_meta_exact = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
viewport_pattern = re.compile(r'<meta[^>]*name=["\']?viewport["\']?[^>]*>', re.IGNORECASE)

def process_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        modified = False
        
        # Inject exact viewport meta
        if viewport_pattern.search(content):
            new_content = viewport_pattern.sub(viewport_meta_exact, content)
            if new_content != content:
                content = new_content
                modified = True
        else:
            # If missing, inject into <head>
            if '<HEAD>' in content.upper():
                content = re.sub(r'(?i)<head>', '<head>\n\t' + viewport_meta_exact, content, count=1)
                modified = True
                
        # Inject CSS
        if '<!-- MOBILE LAYOUT FIXES (Injected) -->' not in content and '<HEAD>' in content.upper():
            content = re.sub(r'(?i)<head>', '<head>\n' + css_fix, content, count=1)
            modified = True
            
        if modified:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Fixed: {filepath}")
            
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

if __name__ == "__main__":
    base_dir = r"C:\My Web Sites\Template1REV"
    for root, dirs, files in os.walk(base_dir):
        if "wp-content" in root or "includes" in root:
            if "plugins" in root: 
                continue
        
        for file in files:
            if file.lower().endswith(".html"):
                process_file(os.path.join(root, file))
