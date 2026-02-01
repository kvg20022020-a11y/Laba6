"""
Скрипт для автоматичної генерації звіту з лабораторної роботи №6
Аспірант: Косарєв Валерій Геннадійович
Напрямок: 051 Економіка
Тема: Задачи кластеризації
"""

import os
import subprocess
import sys
from pathlib import Path
from datetime import datetime
import ast
import importlib
from io import StringIO
import contextlib

# Перевірка наявності необхідних бібліотек
try:
	from docx import Document  # type: ignore
	from docx.shared import Inches, Pt, RGBColor  # type: ignore
	from docx.enum.text import WD_ALIGN_PARAGRAPH  # type: ignore
except ImportError:
	print("Встановлення бібліотеки python-docx...")
	subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
	from docx import Document  # type: ignore
	from docx.shared import Inches, Pt, RGBColor  # type: ignore
	from docx.enum.text import WD_ALIGN_PARAGRAPH  # type: ignore

# Конфігурація
CURRENT_DIR = Path(__file__).parent

REQUIRED_PACKAGES = [
	"pandas",
	"numpy",
	"matplotlib",
	"seaborn",
	"scipy",
	"scikit-learn",
]

# Описи завдань
TASK_DESCRIPTIONS = {
	'l6zada4a1.py': {
		'title': 'Завдання 1: Завантаження та аналіз набору даних IRIS',
		'description': 'Завантаження класичного набору даних IRIS, аналіз характеристик та статистичні розрахунки.',
		'topic': 'Завантаження даних, аналіз статистики'
	},
	'l6zada4a2.py': {
		'title': 'Завдання 2: Нормалізація даних',
		'description': 'Застосування методів нормалізації (Z-score та Min-Max) для підготовки даних до кластеризації.',
		'topic': 'Нормалізація, стандартизація'
	},
	'l6zada4a4.py': {
		'title': 'Завдання 4: Кластеризація алгоритмом K-Means',
		'description': 'Застосування алгоритму k-means для розбиття даних на 3 кластери з візуалізацією.',
		'topic': 'K-means кластеризація, розбиття'
	},
	'l6zada4a6.py': {
		'title': 'Завдання 6: Кластеризація алгоритмом FOREL',
		'description': 'Реалізація алгоритму FOREL для кластеризації даних IRIS з порівнянням результатів.',
		'topic': 'FOREL алгоритм, кластеризація'
	},
}

TEST_INPUTS = {
    'l6zada4a1.py': '',
	'l6zada4a2.py': '',
	'l6zada4a4.py': '3\n',
	'l6zada4a6.py': '1\n',
}


def ensure_packages() -> None:
	"""Перевіряє та встановлює необхідні пакети."""
	missing = []
	for pkg in REQUIRED_PACKAGES:
		try:
			importlib.import_module(pkg)
		except ImportError:
			missing.append(pkg)

	if missing:
		print(f"Встановлення пакетів: {', '.join(missing)}")
		subprocess.check_call([sys.executable, "-m", "pip", "install", *missing])


def get_python_files() -> list:
	"""Збирає всі Python файли у папці, окрім звіту"""
	files = []
	for file in CURRENT_DIR.glob("l6zada4a*.py"):
		if file.name != "Laba6_zvit.py":
			files.append(file)
	return sorted(files, key=lambda x: x.name)


def capture_output(script_path, input_text=None, args=None):
	"""Виконує скрипт та захоплює його вивід"""
	try:
		env = os.environ.copy()
		env['PYTHONIOENCODING'] = 'utf-8'
		env['MPLBACKEND'] = 'Agg'

		cmd = [sys.executable, str(script_path)]
		if args:
			cmd.extend(args)

		# Якщо є вхідні дані, передаємо їх через stdin
		if input_text:
			result = subprocess.run(
				cmd,
				capture_output=True,
				timeout=60,
				input=input_text.encode('utf-8'),
				cwd=str(script_path.parent),
				env=env,
			)
			# Декодуємо вихід з заміною невалідних символів
			stdout_text = result.stdout.decode('utf-8', errors='replace').strip()
			stderr_text = result.stderr.decode('utf-8', errors='replace').strip()
		else:
			result = subprocess.run(
				cmd,
				capture_output=True,
				timeout=60,
				cwd=str(script_path.parent),
				env=env,
			)
			stdout_text = result.stdout.decode('utf-8', errors='replace').strip()
			stderr_text = result.stderr.decode('utf-8', errors='replace').strip()
		
		if result.returncode == 0:
			return stdout_text if stdout_text else stderr_text
		if stdout_text or stderr_text:
			combined = "\n".join([t for t in [stdout_text, stderr_text] if t])
			return combined
		return None
	except subprocess.TimeoutExpired:
		return None
	except Exception:
		return None


def read_file_content(file_path: Path) -> str:
	"""Читає вміст файлу"""
	try:
		return file_path.read_text(encoding='utf-8')
	except Exception as e:
		return f"Помилка читання файлу: {str(e)}"


def add_formatted_code(doc: Document, code_text: str) -> None:
	"""Додає форматований код до документа без скорочень"""
	for line in code_text.split('\n'):
		p = doc.add_paragraph(line if line.strip() else "")
		p.paragraph_format.left_indent = Inches(0.5)
		p.paragraph_format.line_spacing = 1.0
		if p.runs:
			p.runs[0].font.name = 'Consolas'
			p.runs[0].font.size = Pt(8)
			p.runs[0].font.color.rgb = RGBColor(0, 0, 0)


def get_task_conclusions(task_file: str) -> str:
	"""Повертає висновки для конкретного завдання"""
	conclusions = {
		'l6zada4a1.py': 'Виконано завантаження та первинний аналіз набору даних IRIS з розрахунком статистичних характеристик.',
		'l6zada4a2.py': 'Застосовано методи нормалізації даних для підготовки до кластеризації.',
		'l6zada4a4.py': 'Реалізовано алгоритм k-means з візуалізацією результатів розбиття на 3 кластери.',
		'l6zada4a6.py': 'Реалізовано алгоритм FOREL для кластеризації даних із порівнянням результатів.',
	}
	return conclusions.get(task_file, 'Завдання виконано успішно.')


def find_task_images(task_name: str) -> list[Path]:
	"""Знаходить зображення, пов'язані з конкретним завданням"""
	if task_name == 'l6zada4a4.py':
		# Для k-means завдання шукаємо відповідне зображення
		img_path = CURRENT_DIR / 'iris_kmeans_visualization.png'
		if img_path.exists():
			return [img_path]
	elif task_name == 'l6zada4a6.py':
		# Для FOREL завдання шукаємо відповідне зображення
		img_path = CURRENT_DIR / 'iris_forel_visualization.png'
		if img_path.exists():
			return [img_path]
	
	return []


def add_task_images_section(doc: Document, image_paths: list[Path]) -> None:
	"""Додає зображення до розділу завдання"""
	if not image_paths:
		return

	doc.add_heading('ВІЗУАЛІЗАЦІЯ', 2)
	for img_path in image_paths:
		try:
			doc.add_paragraph(f"Файл: {img_path.name}")
			doc.add_picture(str(img_path), width=Inches(6))
			last_paragraph = doc.paragraphs[-1]
			last_paragraph.paragraph_format.space_after = Pt(12)
		except Exception as e:
			doc.add_paragraph(f"Не вдалося додати зображення {img_path.name}: {e}")


def create_report() -> Path:
	"""Створює звіт у форматі DOCX"""

	ensure_packages()

	py_files = get_python_files()
	task_results = {}

	print("\nЗбір результатів виконання...")

	for task_file in py_files:
		input_text = TEST_INPUTS.get(task_file.name)
		output = capture_output(task_file, input_text=input_text)

		if output is None:
			task_results[task_file.name] = "(Без виводу)"
			print(f"⊘ {task_file.name}: результат не отримано")
		else:
			task_results[task_file.name] = output if output.strip() else "(Без виводу)"
			print(f"✓ {task_file.name}: OK")

	# Створюємо документ
	doc = Document()

	# Налаштування стилів
	style = doc.styles['Normal']
	font = style.font
	font.name = 'Times New Roman'
	font.size = Pt(12)

	# Титульна сторінка
	title = doc.add_heading('ЗВІТ', 0)
	title.alignment = WD_ALIGN_PARAGRAPH.CENTER

	subtitle = doc.add_paragraph('з лабораторної роботи №6')
	subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
	subtitle.runs[0].font.size = Pt(14)
	subtitle.runs[0].font.bold = True

	theme_p = doc.add_paragraph()
	theme_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
	theme_run = theme_p.add_run(
		'Тема: Задачи кластеризації'
	)
	theme_run.font.size = Pt(12)
	theme_run.font.italic = True

	doc.add_paragraph()

	subject = doc.add_paragraph('Дисципліна: Машинне навчання, обробка великих масивів даних')
	subject.alignment = WD_ALIGN_PARAGRAPH.CENTER

	doc.add_paragraph()
	doc.add_paragraph()

	info = doc.add_paragraph()
	info.alignment = WD_ALIGN_PARAGRAPH.RIGHT
	info_run = info.add_run(
		f'Виконав: Косарєв Валерій Геннадійович\n'
		f'Напрямок: 051 Економіка\n'
		f'Дата: {datetime.now().strftime("%d.%m.%Y")}'
	)
	info_run.font.size = Pt(12)

	doc.add_page_break()

	# Зміст
	toc = doc.add_heading('ЗМІСТ', 1)
	toc.alignment = WD_ALIGN_PARAGRAPH.CENTER

	for i, file_path in enumerate(py_files, 1):
		filename = file_path.name
		if filename in TASK_DESCRIPTIONS:
			task_info = TASK_DESCRIPTIONS[filename]
			doc.add_paragraph(f"{i}. {task_info['title']}", style='List Bullet')

	doc.add_page_break()

	# Теоретичні відомості
	doc.add_heading('1. ТЕОРЕТИЧНІ ВІДОМОСТІ', 1)
	theory_text = (
		"Тема. Задачи кластеризації.\n\n"
		"Мета. Набути умінь та навичок розробки програм для виконання розбиття бази даних на кластери за допомогою метода k-means за допомогою мови програмування Python.\n\n"
		"Кластеризація — це задача розбиття набору об'єктів на групи (кластери) таким чином, щоб об'єкти в одному кластері були більш подібні один до одного, ніж об'єктам в інших кластерах. Це один з найважливіших завдань аналізу даних та машинного навчання.\n\n"
		"Основні методи кластеризації включають:\n"
		"1. K-means — ітераційний алгоритм, що мінімізує суму відстаней від точок до центроїдів кластерів\n"
		"2. FOREL — алгоритм сферичної кластеризації на основі поїздів\n"
		"3. Ієрархічна кластеризація — побудова дерева кластерів\n"
		"4. DBSCAN — алгоритм на основі щільності\n\n"
		"Вибір алгоритму залежить від природи даних, кількості кластерів та інших факторів."
	)
	doc.add_paragraph(theory_text)
	doc.add_page_break()

	# Основна частина
	doc.add_heading('2. РЕЗУЛЬТАТИ ВИКОНАННЯ ЗАВДАНЬ', 1)

	for task_num, file_path in enumerate(py_files, 1):
		filename = file_path.name

		if filename in TASK_DESCRIPTIONS:
			task_info = TASK_DESCRIPTIONS[filename]
			doc.add_heading(f"{task_num}. {task_info['title']}", 1)
		else:
			doc.add_heading(f"{task_num}. {filename}", 1)
			task_info = {'description': 'Виконання завдання', 'topic': 'Python'}

		# 1. Короткий огляд
		doc.add_heading('1. Короткий огляд', 2)
		overview = f"{task_info['description']}\nТема: {task_info['topic']}"
		overview_para = doc.add_paragraph(overview)
		overview_para.paragraph_format.left_indent = Inches(0.5)
		doc.add_paragraph()

		# 2. Вихідний код
		doc.add_heading('2. Вихідний код:', 2)
		code_content = read_file_content(file_path)
		add_formatted_code(doc, code_content)
		doc.add_paragraph()

		# 3. Результат виконання
		doc.add_heading('3. Результат виконання:', 2)
		output = task_results.get(filename, "(Без виводу)")
		for line in output.split('\n'):
			if line.strip():
				p = doc.add_paragraph(line)
				p.paragraph_format.left_indent = Inches(0.5)
				if p.runs:
					p.runs[0].font.name = 'Consolas'
					p.runs[0].font.size = Pt(9)
					p.runs[0].font.color.rgb = RGBColor(0, 100, 0)
			else:
				doc.add_paragraph()

		doc.add_paragraph()

		# Додавання зображень, якщо вони відповідають завданню
		task_images = find_task_images(filename)
		if task_images:
			add_task_images_section(doc, task_images)
			doc.add_paragraph()

		# 4. Висновки
		doc.add_heading('4. Висновки:', 2)
		conclusions = get_task_conclusions(filename)
		conclusion_para = doc.add_paragraph(conclusions)
		conclusion_para.paragraph_format.left_indent = Inches(0.5)

		if task_num < len(py_files):
			doc.add_page_break()

	# Висновки
	doc.add_page_break()
	doc.add_heading('3. ВИСНОВКИ', 1)
	general_conclusion = (
		"Під час виконання лабораторної роботи №6 було опановано практичні навички розбиття даних на кластери за допомогою сучасних алгоритмів машинного навчання. "
		"Засвоєно принципи роботи алгоритму k-means та алгоритму FOREL для кластеризації. "
		"На прикладі класичного набору даних IRIS демонстровано процес підготовки даних (нормалізацію) та застосування алгоритмів кластеризації. "
		"Отримані результати показують практичне застосування цих методів для аналізу та розуміння структури даних."
	)
	doc.add_paragraph(general_conclusion)

	# Контрольні запитання
	doc.add_heading('4. ВІДПОВІДІ НА КОНТРОЛЬНІ ЗАПИТАННЯ', 1)

	doc.add_heading('4.1 Поняття кластеризації.', 2)
	q1 = (
		"Кластеризація — це завдання розбиття набору об'єктів на групи (кластери) таким чином, щоб об'єкти в одному кластері були подібні один до одного "
		"і відрізнялися від об'єктів в інших кластерах. На відміну від класифікації, кластеризація є навчанням без учителя, оскільки немає заздалегідь визначених міток класів. "
		"Результати кластеризації залежать від вибору метрики подібності та алгоритму кластеризації."
	)
	doc.add_paragraph(q1)

	doc.add_heading('4.2 Основні задачи кластеризації.', 2)
	q2 = (
		"Основні задачи кластеризації включають: "
		"1) Визначення оптимальної кількості кластерів — найбільш складна задача, оскільки кількість кластерів часто невідома заздалегідь; "
		"2) Вибір метрики подібності (евклідова відстань, манхеттенська, косинус) та алгоритму кластеризації; "
		"3) Масштабування та нормалізація даних для однакового внеску всіх ознак; "
		"4) Інтерпретація результатів — розуміння сенсу отриманих кластерів; "
		"5) Оцінка якості кластеризації за допомогою внутрішніх та зовнішніх показників (силует, індекс Калінські-Харабаса та інші)."
	)
	doc.add_paragraph(q2)

	doc.add_heading('4.3 Алгоритм k-means.', 2)
	q3 = (
		"K-means — це популярний ітераційний алгоритм кластеризації, який працює наступним чином: "
		"1) Ініціалізація: випадково або за допомогою специфічного методу вибираються k центроїдів; "
		"2) Присвоєння: кожен об'єкт присвоюється найближчому центроїду на основі евклідової відстані; "
		"3) Оновлення: центроїди переміщуються в центр маси своїх відповідних кластерів; "
		"4) Повтор: кроки 2-3 повторюються доки центроїди не стабілізуються або не буде досягнута максимальна кількість ітерацій. "
		"K-means мінімізує внутрішньогрупову суму квадратів відстаней. Переваги: простота, швидкість. Недоліки: залежність від вибору k, локальні оптими."
	)
	doc.add_paragraph(q3)

	doc.add_heading('4.4 Алгоритм FOREL.', 2)
	q4 = (
		"FOREL (Formal Elements) — це алгоритм сферичної кластеризації, що використовує принцип поїздів (сфер). "
		"Алгоритм: 1) Обирається випадкова точка як центр сфери радіусу R; 2) Всі точки всередині сфери включаються в кластер; "
		"3) Обчислюється новий центр мас цих точок; 4) Сфера переміщується в новий центр; 5) Кроки 2-4 повторюються доки центр не стабілізується; "
		"6) Всі точки кластеру видаляються і процес повторюється для решти точок. "
		"FOREL корисний для виявлення кластерів невідомої форми та кількості, але більш обчислювально витратний ніж k-means."
	)
	doc.add_paragraph(q4)

	output_path = CURRENT_DIR / f'Звіт_Лабораторна_6_{datetime.now().strftime("%Y%m%d")}.docx'
	doc.save(str(output_path))

	print(f"\n✓ Звіт успішно створено: {output_path}")
	print(f"✓ Проаналізовано файлів: {len(py_files)}")
	print(f"✓ Розмір файлу: {output_path.stat().st_size / 1024:.2f} KB")

	return output_path


if __name__ == '__main__':
	print("=" * 70)
	print("Генерація звіту з лабораторної роботи №6")
	print("=" * 70)

	try:
		create_report()
		print()
		print("=" * 70)
		print("Звіт готовий!")
		print("=" * 70)
	except Exception as e:
		print(f"✗ Помилка при створенні звіту: {e}")
		import traceback
		traceback.print_exc()
