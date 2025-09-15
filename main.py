import os
import subprocess
import datetime
import calendar


def generate_latex(year):
    output_dir = f"latex_output/{year}"
    os.makedirs(output_dir, exist_ok=True)

    template = r"""
    \documentclass{{article}}
    \usepackage{{longtable}}
    \usepackage{{array}}
    \usepackage{{geometry}}
    \usepackage{{fontsize}}
    \geometry{{a4paper, margin=0.25cm}}

    \begin{{document}}

    \large % Increase font size
    
    \begin{{center}}
        \textbf{{ {month_title}}}
    \end{{center}}

    \centering
    \renewcommand{{\arraystretch}}{{1.7}}
    \begin{{tabular}}{{|l|>{{\hspace{{3em}}}}c<{{\hspace{{3em}}}}|>{{\hspace{{3em}}}}c<{{\hspace{{3em}}}}|>{{\hspace{{3em}}}}c<{{\hspace{{3em}}}}|}}
            \hline
            & 07:00 - 12:00 & 12:00 - 17:00 & 17:00 - 22:00 \\
            \hline
            {rows}
    \end{{tabular}}
    \end{{document}}
    """

    weekday_names = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]

    for month in range(1, 13):
        month_name = \
            ["", "Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"][month]
        rows = ""
        days_in_month = calendar.monthrange(year, month)[1]
        for day in range(1, days_in_month + 1):
            weekday = datetime.date(year, month, day).weekday()  # Montag=0 … Sonntag=6
            weekday_label = weekday_names[weekday]
            rows += f"{day}. {weekday_label} & & & \\\\\n            \\hline\n"
        latex_code = template.format(rows=rows, month_title=(month_name + " " + str(year))
                                     )
        tex_file = f"{output_dir}/{month_name}.tex"
        with open(tex_file, "w", encoding="utf-8") as f:
            f.write(latex_code)

        # Compile LaTeX to PDF
        subprocess.run(["pdflatex", "-output-directory", output_dir, tex_file], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.remove(tex_file)
        os.remove(f"{output_dir}/{month_name}.log")
        os.remove(f"{output_dir}/{month_name}.aux")


def main():
    year = int(input("Geben Sie ein Jahr ein: "))
    generate_latex(year)
    print(f"PDF-Dateien für das Jahr {year} wurden generiert und im Ordner 'latex_output/{year}' gespeichert.")


if __name__ == "__main__":
    main()
