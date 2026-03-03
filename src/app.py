from flask import Flask, render_template, request, redirect, url_for
import os
from config import Config
from github_analyzer import GitHubAnalyzer
from documentation_generator import DocumentationGenerator
from architecture_diagram_generator import ArchitectureDiagramGenerator
from report_generator import ReportGenerator
import markdown2

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        github_url = request.form.get('github_url')
        if not github_url:
            return render_template('index.html', error='Please provide a GitHub URL')
        try:
            Config.validate()
            analyzer = GitHubAnalyzer(Config.GITHUB_TOKEN)
            repo_analysis = analyzer.analyze_repository(github_url)
            doc_gen = DocumentationGenerator()
            documentation = doc_gen.generate_documentation(repo_analysis)
            diag_gen = ArchitectureDiagramGenerator(Config.OUTPUT_DIR)
            diagrams = diag_gen.generate_diagram(repo_analysis, repo_analysis['name'])
            report_gen = ReportGenerator(Config.OUTPUT_DIR)
            report_path = report_gen.generate_report(repo_analysis, documentation, diagrams, repo_analysis['name'])

            # convert markdown sections to HTML for display
            overview_html = markdown2.markdown(documentation.get('overview', ''))
            purpose_html = markdown2.markdown(documentation.get('purpose_and_goals', ''))
            features_html = markdown2.markdown(documentation.get('key_features', ''))
            architecture_html = markdown2.markdown(documentation.get('architecture', ''))
            getting_started_html = markdown2.markdown(documentation.get('getting_started', ''))
            resources_html = markdown2.markdown(documentation.get('learning_resources', {}).get('tech_resources', ''))

            return render_template('result.html',
                                   repo=repo_analysis,
                                   documentation=documentation,
                                   overview_html=overview_html,
                                   purpose_html=purpose_html,
                                   features_html=features_html,
                                   architecture_html=architecture_html,
                                   getting_started_html=getting_started_html,
                                   resources_html=resources_html,
                                   diagrams=diagrams,
                                   report_path=report_path)
        except Exception as e:
            return render_template('index.html', error=str(e))
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
