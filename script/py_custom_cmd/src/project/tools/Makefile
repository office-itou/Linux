# =============================================================================
# Python プロジェクト管理用 Makefile (自動生成版・最軽量ビルド)
# =============================================================================
# ⚠️ このファイルは Makefile.tmpl からスクリプトによって自動生成されています。
# ⚠️ 直接編集せず、Makefile.tmpl または自動生成スクリプト側を修正してください。
# =============================================================================

PYTHON        = python3
PIP           = pip
PYINSTALLER   = pyinstaller

PROJECT_NAME  := $(notdir $(CURDIR))
VENV_PATH     := $(HOME)/.venv_$(PROJECT_NAME)
ifneq ($(wildcard $(VENV_PATH)/bin/python3),)
    PYTHON    := $(VENV_PATH)/bin/python3
endif
PIP           := $(VENV_PATH)/bin/pip
PYINSTALLER   := $(VENV_PATH)/bin/pyinstaller

PIP_INSTALL   = pyinstaller \
                ruff \
                setuptools \
                pandas \
                pandas-stubs \
                python-gettext \
                fasteners \
                matplotlib \
                beautifulsoup4
APT_INSTALL   = python3-tk \
                python3-aiohttp \
                python3-aiofiles \
                python3-natsort

BUILD_ONEDIR  = --onedir
BUILD_ONEFILE = --onefile
BUILD_ONETYPE = $(BUILD_ONEFILE)

CFG_CUI       = --console
CFG_GUI       = --windowed

MAIN_SCRIPT   = 
EXE_NAME      = 

TARGET_SCRIPT = creation_of_functions_init_file.py \
                creation_of_the_ipxe_menu.py \
                management_of_shared_data.py \
                test_get_web_file_info.py

TARGET_EXES   = $(TARGET_SCRIPT:.py=)

EXCLUDE_BASE  = --exclude-module="matplotlib" \
                --exclude-module="numpy" \
                --exclude-module="scipy" \
                --exclude-module="PIL" \
                --exclude-module="unittest" \
                --exclude-module="pydoc" \
                --exclude-module="openpyxl" \
                --exclude-module="lxml"

EXCLUDE_CUI   = $(EXCLUDE_BASE) \
                --exclude-module="tkinter" \
                --exclude-module="tkinter.test" \
                --exclude-module="Tkinter" \
                --exclude-module="_tkinter"

EXCLUDE_GUI   = $(EXCLUDE_BASE)

UNIQUE_SUFFIX := $(USER)_$(PROJECT_NAME)
TMP_WORK_DIR  := /tmp/pyinstaller_work_$(UNIQUE_SUFFIX)
WORK_PATH     = --workpath="$(TMP_WORK_DIR)"

SRC_DIR      = /srv/user/private/src/git/linux/script/py_custom_cmd/src
LIBS_DIR     = $(SRC_DIR)/common
UTILS_DIR    = $(LIBS_DIR)/utils
SHARED_DIR   = $(LIBS_DIR)/shared
PROJECT_DIR  = $(SRC_DIR)/project
IMPORT_DIR   = $(PROJECT_DIR)/autoinst
CURRENT_DIR  = $(CURDIR)
LIB_DIRS     = --paths $(CURRENT_DIR):$(SHARED_DIR):$(SHARED_DIR):$(IMPORT_DIR)

.PHONY: help install run build clean ruff-init path-init gen-make $(TARGET_EXES)

help:
	@echo "利用可能なコマンド一覧:"
	@echo "  make gen-make - スクリプトのインポート関係を自動解析し Makefile を再生成します"
	@echo "  make install  - ホームディレクトリ配下に仮想環境を作成しライブラリを揃えます"
	@echo "  make build    - 各ターゲットの個別最適化 (CUI/GUI自動切り替え) で最軽量ビルドを行います"
	@echo "  make clean    - ビルド一時ファイルや仮想環境まで一括でクリーンアップします"

install:
	@echo "📦 仮想環境を作成しています: $(VENV_PATH)"
	@if [ -n "$(VENV_PATH)" ] && [ -d "$(VENV_PATH)" ]; then rm -rf "$(VENV_PATH)"; fi
	python3 -m venv --system-site-packages $(VENV_PATH)
	$(PIP) install --upgrade pip $(PIP_INSTALL)
	$(MAKE) ruff-init
	$(MAKE) path-init

build: $(TARGET_EXES)

# =============================================================================
# 🌟 ターゲットごとの個別最適化設定（自動挿入領域）
# =============================================================================

	# --- creation_of_functions_init_file.py (CUI Mode) --------------------------------------
creation_of_functions_init_file          :   IMPORT_PKGS     = \
                                                --hidden-import="creation_of_functions_init_file"
creation_of_functions_init_file          :   ADD_DATA_FILE   =
creation_of_functions_init_file          :   BUILD_WINTYPE   = $(CFG_CUI)
creation_of_functions_init_file          :   EXCLUDE_PKGS    = $(EXCLUDE_CUI)

# --- creation_of_the_ipxe_menu.py (CUI Mode) --------------------------------------
creation_of_the_ipxe_menu                :   IMPORT_PKGS     = \
                                                --hidden-import="common.shared.my_common_cfg" \
                                                --hidden-import="common.shared.my_convert" \
                                                --hidden-import="common.shared.my_distribution_dat" \
                                                --hidden-import="common.shared.my_func_check_root" \
                                                --hidden-import="common.shared.my_func_generate_ipxe_menu" \
                                                --hidden-import="common.shared.my_media_dat" \
                                                --hidden-import="common.shared.my_shared" \
                                                --hidden-import="common.utils.my_argument" \
                                                --hidden-import="common.utils.my_colors" \
                                                --hidden-import="common.utils.my_config" \
                                                --hidden-import="common.utils.my_debug" \
                                                --hidden-import="common.utils.my_error" \
                                                --hidden-import="common.utils.my_file_api" \
                                                --hidden-import="common.utils.my_json" \
                                                --hidden-import="common.utils.my_language" \
                                                --hidden-import="common.utils.my_markdown" \
                                                --hidden-import="common.utils.my_mem_usage" \
                                                --hidden-import="common.utils.my_message" \
                                                --hidden-import="common.utils.my_string" \
                                                --hidden-import="common.utils.my_time" \
                                                --hidden-import="creation_of_the_ipxe_menu"
creation_of_the_ipxe_menu                :   ADD_DATA_FILE   =
creation_of_the_ipxe_menu                :   BUILD_WINTYPE   = $(CFG_CUI)
creation_of_the_ipxe_menu                :   EXCLUDE_PKGS    = $(EXCLUDE_CUI)

# --- management_of_shared_data.py (CUI Mode) --------------------------------------
management_of_shared_data                :   IMPORT_PKGS     = \
                                                --hidden-import="common.shared.my_common_cfg" \
                                                --hidden-import="common.shared.my_convert" \
                                                --hidden-import="common.shared.my_distribution_dat" \
                                                --hidden-import="common.shared.my_func_check_root" \
                                                --hidden-import="common.shared.my_func_generate_markdown" \
                                                --hidden-import="common.shared.my_func_init_comp" \
                                                --hidden-import="common.shared.my_media_dat" \
                                                --hidden-import="common.shared.my_shared" \
                                                --hidden-import="common.utils.my_argument" \
                                                --hidden-import="common.utils.my_colors" \
                                                --hidden-import="common.utils.my_config" \
                                                --hidden-import="common.utils.my_debug" \
                                                --hidden-import="common.utils.my_error" \
                                                --hidden-import="common.utils.my_file_api" \
                                                --hidden-import="common.utils.my_json" \
                                                --hidden-import="common.utils.my_language" \
                                                --hidden-import="common.utils.my_markdown" \
                                                --hidden-import="common.utils.my_mem_usage" \
                                                --hidden-import="common.utils.my_message" \
                                                --hidden-import="common.utils.my_string" \
                                                --hidden-import="common.utils.my_time" \
                                                --hidden-import="management_of_shared_data"
management_of_shared_data                :   ADD_DATA_FILE   =
management_of_shared_data                :   BUILD_WINTYPE   = $(CFG_CUI)
management_of_shared_data                :   EXCLUDE_PKGS    = $(EXCLUDE_CUI)

# --- test_get_web_file_info.py (CUI Mode) --------------------------------------
test_get_web_file_info                   :   IMPORT_PKGS     = \
                                                --hidden-import="common.shared.my_async_api" \
                                                --hidden-import="common.shared.my_common_cfg" \
                                                --hidden-import="common.shared.my_convert" \
                                                --hidden-import="common.shared.my_distribution_dat" \
                                                --hidden-import="common.shared.my_func_check_root" \
                                                --hidden-import="common.shared.my_func_generate_markdown" \
                                                --hidden-import="common.shared.my_func_init_arg" \
                                                --hidden-import="common.shared.my_media_dat" \
                                                --hidden-import="common.shared.my_shared" \
                                                --hidden-import="common.utils.my_argument" \
                                                --hidden-import="common.utils.my_colors" \
                                                --hidden-import="common.utils.my_config" \
                                                --hidden-import="common.utils.my_debug" \
                                                --hidden-import="common.utils.my_error" \
                                                --hidden-import="common.utils.my_file_api" \
                                                --hidden-import="common.utils.my_infofile" \
                                                --hidden-import="common.utils.my_infoweb" \
                                                --hidden-import="common.utils.my_json" \
                                                --hidden-import="common.utils.my_language" \
                                                --hidden-import="common.utils.my_markdown" \
                                                --hidden-import="common.utils.my_mem_usage" \
                                                --hidden-import="common.utils.my_message" \
                                                --hidden-import="common.utils.my_process" \
                                                --hidden-import="common.utils.my_string" \
                                                --hidden-import="common.utils.my_time" \
                                                --hidden-import="common.utils.my_web_api" \
                                                --hidden-import="test_get_web_file_info"
test_get_web_file_info                   :   ADD_DATA_FILE   =
test_get_web_file_info                   :   BUILD_WINTYPE   = $(CFG_CUI)
test_get_web_file_info                   :   EXCLUDE_PKGS    = $(EXCLUDE_CUI)


# =============================================================================
# 💡 共通ビルドルール (静的パターンルール)
# =============================================================================
$(TARGET_EXES): %: %.py
	@mkdir -p $(TMP_WORK_DIR)
	@echo "🚀 ビルド中: $< -> dist/$@ (個別最適化モード)"
	$(PYINSTALLER) $(BUILD_ONETYPE) $(BUILD_WINTYPE) $(LIB_DIRS) $(IMPORT_PKGS) $(EXCLUDE_PKGS) $(ADD_DATA_FILE) $(WORK_PATH) --name=$@ $<
	@if [ -d $(TMP_WORK_DIR) ]; then rm -rf $(TMP_WORK_DIR); fi
	@echo "--------------------------------------------------"
	@echo "ビルド成功！ 'dist/$*' が生成されました。"
	@echo "--------------------------------------------------"

clean:
	@rm -rf build dist __pycache__ .pytest_cache *.spec Makefile
	@if [ -n "$(TMP_WORK_DIR)" ] && [ -d "$(TMP_WORK_DIR)" ]; then rm -rf "$(TMP_WORK_DIR)"; fi
	@if [ -n "$(VENV_PATH)" ] && [ -d "$(VENV_PATH)" ]; then rm -rf "$(VENV_PATH)"; fi
	@echo "クリーンアップが完了しました。Makefileも削除されたため必要に応じて make -f Makefile.tmpl gen-make を実行してください。"

gen-make:
	generate_hidden_imports.py

ruff-init: LOCAL_PY_FILES   = $(shell find . -maxdepth 1 -name "*.py" ! -name "$(MAIN_SCRIPT)" | sed 's|.*/||;s|\.py$$||')
ruff-init: LOCAL_DIR_FILES  = $(shell find . -maxdepth 1 -type d ! -name "." ! -name "__pycache__" ! -name "build" ! -name "dist" ! -name ".*" | sed 's|.*/||')
ruff-init: RUFF_LOCAL_FOLDERS = $(shell echo '$(LOCAL_PY_FILES) $(LOCAL_DIR_FILES)' | tr -s ' ' | sed 's/^ *//;s/ *$$//;s/ /", "/g;s/^/["/;s/$$/"]/')
ruff-init:
	@echo "ruff.toml を自動生成しています..."
	@echo '[lint]' > ruff.toml
	@echo 'select = ["I", "E", "F"]' >> ruff.toml
	@echo 'ignore = ["EXE002"]' >> ruff.toml
	@echo '' >> ruff.toml
	@echo '[lint.isort]' >> ruff.toml
	@echo 'lines-after-imports = 2' >> ruff.toml
	@echo 'known-local-folder = $(RUFF_LOCAL_FOLDERS)' >> ruff.toml

path-init: USER_SITE_DIR = $(shell $(PYTHON) -m site --user-site)
path-init: PTH_FILE      = $(USER_SITE_DIR)/my_lib.pth
path-init:
	@mkdir -p $(USER_SITE_DIR)
	@echo "$(SRC_DIR)" > $(PTH_FILE)
	@echo "$(LIBS_DIR)" >> $(PTH_FILE)
	@echo "$(UTILS_DIR)" >> $(PTH_FILE)
	@echo "$(SHARED_DIR)" >> $(PTH_FILE)
	@echo "$(PROJECT_DIR)" >> $(PTH_FILE)
