import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from typing import List, Dict, Any
from datetime import datetime

class DataManager:
    """Gerenciador de dados JSON para componentes da aplicação"""
    
    def __init__(self):
        self.data_dir = "./project/src/app/data"
        self.ensure_data_dir()
        self.ensure_json_files()
        self.load_all_data()
    
    def ensure_data_dir(self):
        """Cria o diretório de dados se não existir"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def ensure_json_files(self):
        """Cria os arquivos JSON com dados padrão se não existirem"""
        default_data = {
            "upcomingEvents.json": [
                {
                    "id": 1,
                    "title": "Campeonato Nacional de Robótica 2026",
                    "date": "15-17 de Junho, 2026",
                    "location": "São Paulo, SP",
                    "category": "Múltiplas Categorias",
                    "status": "Inscrições Abertas",
                },
                {
                    "id": 2,
                    "title": "RoboCup International",
                    "date": "20-25 de Agosto, 2026",
                    "location": "Tóquio, Japão",
                    "category": "Autônomo",
                    "status": "Classificatórias",
                },
                {
                    "id": 3,
                    "title": "Battle Bots Brazil",
                    "date": "10-12 de Setembro, 2026",
                    "location": "Rio de Janeiro, RJ",
                    "category": "Combate",
                    "status": "Confirmado",
                },
            ],
            "news.json": [
                {
                    "id": 1,
                    "title": "RoboTeam conquista 1º lugar no Campeonato Estadual",
                    "date": "15 de Abril, 2026",
                    "excerpt": "Com o robô Titan X-1, nossa equipe dominou a categoria de combate e trouxe mais um troféu para casa.",
                    "image": "bg-gradient-to-br from-yellow-600 to-orange-600",
                },
                {
                    "id": 2,
                    "title": "Novo patrocinador se junta à equipe",
                    "date": "02 de Abril, 2026",
                    "excerpt": "TechCorp Brasil se torna nosso mais novo patrocinador, investindo em tecnologia e desenvolvimento.",
                    "image": "bg-gradient-to-br from-blue-600 to-purple-600",
                },
                {
                    "id": 3,
                    "title": "Navigator AI recebe prêmio de inovação",
                    "date": "28 de Março, 2026",
                    "excerpt": "Nosso robô autônomo foi reconhecido pela implementação de IA avançada em competições de robótica.",
                    "image": "bg-gradient-to-br from-green-600 to-teal-600",
                },
                {
                    "id": 4,
                    "title": "Equipe se prepara para RoboCup Internacional",
                    "date": "20 de Março, 2026",
                    "excerpt": "Treinos intensivos e melhorias no Navigator AI para representar o Brasil no Japão.",
                    "image": "bg-gradient-to-br from-red-600 to-pink-600",
                },
            ],
            "leadership.json": [
                {
                    "id": 1,
                    "name": "Ana Silva",
                    "role": "Presidente",
                    "image": None,
                },
                {
                    "id": 2,
                    "name": "Carlos Mendes",
                    "role": "Vice-Presidente",
                    "image": None,
                },
            ],
            "members.json": [
                {
                    "id": 3,
                    "name": "Beatriz Santos",
                    "role": "Gerente de Projetos",
                    "image": None,
                },
                {
                    "id": 4,
                    "name": "Diego Oliveira",
                    "role": "Líder de Programação",
                    "image": None,
                },
                {
                    "id": 5,
                    "name": "Fernanda Costa",
                    "role": "Líder de Mecânica",
                    "image": None,
                },
                {
                    "id": 6,
                    "name": "Gabriel Alves",
                    "role": "Líder de Eletrônica",
                    "image": None,
                },
                {
                    "id": 7,
                    "name": "Helena Rocha",
                    "role": "Designer",
                    "image": None,
                },
                {
                    "id": 8,
                    "name": "Igor Ferreira",
                    "role": "Desenvolvedor",
                    "image": None,
                },
                {
                    "id": 9,
                    "name": "Julia Martins",
                    "role": "Engenheira Mecânica",
                    "image": None,
                },
                {
                    "id": 10,
                    "name": "Lucas Pereira",
                    "role": "Engenheiro Eletrônico",
                    "image": None,
                },
                {
                    "id": 11,
                    "name": "Mariana Lima",
                    "role": "Analista de Dados",
                    "image": None,
                },
            ],
            "robots.json": [
                {
                    "id": 1,
                    "name": "Titan X-1",
                    "category": "Combate",
                    "weight": "15 kg",
                    "year": "2026",
                    "description": "Robô de combate equipado com sistema de ataque frontal e blindagem reforçada.",
                    "features": ["Blindagem de titânio", "Motor 24V", "Controle remoto 2.4GHz", "Bateria Li-Po 5000mAh"],
                    "achievements": ["1º lugar - Campeonato Nacional 2025", "Melhor Design - RoboCup 2025"],
                },
                {
                    "id": 2,
                    "name": "Velocity Pro",
                    "category": "Velocidade",
                    "weight": "8 kg",
                    "year": "2025",
                    "description": "Projetado para competições de velocidade com tração nas quatro rodas e aerodinâmica otimizada.",
                    "features": ["Tração 4x4", "Velocidade máx. 45 km/h", "Sensores ultrassônicos", "Chassis em fibra de carbono"],
                    "achievements": ["2º lugar - Speed Challenge 2025", "Recorde de velocidade - 44.8 km/h"],
                },
                {
                    "id": 3,
                    "name": "Navigator AI",
                    "category": "Autônomo",
                    "weight": "12 kg",
                    "year": "2024",
                    "description": "Robô autônomo com inteligência artificial para navegação e tomada de decisões.",
                    "features": ["Visão computacional", "LIDAR 360°", "IA para pathfinding", "Processador Raspberry Pi 5"],
                    "achievements": ["1º lugar - Autonomous Challenge 2024", "Prêmio Inovação Tecnológica"],
                },
            ],
        }
        
        for filename, data in default_data.items():
            filepath = os.path.join(self.data_dir, filename)
            if not os.path.exists(filepath):
                try:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        json.dump(data, f, ensure_ascii=False, indent=2)
                except Exception as e:
                    messagebox.showerror("Erro", f"Erro ao criar {filename}: {e}")
    
    def load_all_data(self):
        """Carrega todos os dados JSON"""
        self.upcomingEvents = self.load_json("upcomingEvents.json", [])
        self.news = self.load_json("news.json", [])
        self.leadership = self.load_json("leadership.json", [])
        self.members = self.load_json("members.json", [])
        self.robots = self.load_json("robots.json", [])
    
    def load_json(self, filename: str, default: Any) -> Any:
        """Carrega um arquivo JSON"""
        filepath = os.path.join(self.data_dir, filename)
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao carregar {filename}: {e}")
                return default
        return default
    
    def save_json(self, filename: str, data: Any):
        """Salva dados em um arquivo JSON"""
        filepath = os.path.join(self.data_dir, filename)
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("Sucesso", f"{filename} salvo com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar {filename}: {e}")
    
    def get_next_id(self, data_list: List[Dict]) -> int:
        """Retorna o próximo ID disponível"""
        if not data_list:
            return 1
        return max(item.get('id', 0) for item in data_list) + 1


class DataManagerUI:
    """Interface gráfica para gerenciar dados"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Gerenciador de Dados - Overload Robotics")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        self.manager = DataManager()
        self.current_page = None
        self.current_data = None
        self.current_action = None
        self.editing_index = None
        
        self.create_main_menu()
    
    def clear_window(self):
        """Limpa todos os widgets da janela"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def create_main_menu(self):
        """Cria o menu principal"""
        self.clear_window()
        
        frame = ttk.Frame(self.root)
        frame.pack(pady=40, padx=20, fill=tk.BOTH, expand=True)
        
        label = ttk.Label(frame, text="Selecione a página que deseja editar:", 
                         font=('Arial', 14, 'bold'))
        label.pack(pady=20)
        
        button_style = {'width': 40, 'pady': 15, 'font': ('Arial', 12)}
        
        ttk.Button(frame, text="📅 Campeonatos", 
                   command=lambda: self.select_page("championships")).pack(pady=10)
        ttk.Button(frame, text="👥 Membros", 
                   command=lambda: self.select_page("members")).pack(pady=10)
        ttk.Button(frame, text="🤖 Robôs", 
                   command=lambda: self.select_page("robots")).pack(pady=10)
    
    def select_page(self, page: str):
        """Seleciona uma página e mostra opções de ação"""
        self.current_page = page
        self.show_action_menu()
    
    def show_action_menu(self):
        """Mostra menu de ações (adicionar, editar, excluir)"""
        self.clear_window()
        
        frame = ttk.Frame(self.root)
        frame.pack(pady=40, padx=20, fill=tk.BOTH, expand=True)
        
        page_names = {
            "championships": "Campeonatos",
            "members": "Membros",
            "robots": "Robôs"
        }
        
        label = ttk.Label(frame, text=f"Página: {page_names[self.current_page]}", 
                         font=('Arial', 12, 'bold'))
        label.pack(pady=20)
        
        label2 = ttk.Label(frame, text="O que você deseja fazer?", 
                          font=('Arial', 12))
        label2.pack(pady=20)
        
        ttk.Button(frame, text="➕ Adicionar registro", 
                   command=lambda: self.select_content_type("add")).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="✏️ Editar registro", 
                   command=lambda: self.select_content_type("edit")).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="🗑️ Excluir registro", 
                   command=lambda: self.select_content_type("delete")).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="👈 Voltar", 
                   command=self.create_main_menu).pack(pady=10, fill=tk.X)
    
    def select_content_type(self, action: str):
        """Seleciona qual tipo de conteúdo editar (Championships tem 2 tipos)"""
        self.current_action = action
        
        if self.current_page == "championships":
            self.show_championship_content_menu()
        else:
            self.show_data_list()
    
    def show_championship_content_menu(self):
        """Menu para escolher entre upcomingEvents e news"""
        self.clear_window()
        
        frame = ttk.Frame(self.root)
        frame.pack(pady=40, padx=20, fill=tk.BOTH, expand=True)
        
        label = ttk.Label(frame, text="Qual seção deseja editar?", 
                         font=('Arial', 12, 'bold'))
        label.pack(pady=20)
        
        ttk.Button(frame, text="📆 Próximos Campeonatos", 
                   command=lambda: self.set_current_data("upcomingEvents")).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="📰 Notícias", 
                   command=lambda: self.set_current_data("news")).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="👈 Voltar", 
                   command=self.show_action_menu).pack(pady=10, fill=tk.X)
    
    def set_current_data(self, content_type: str):
        """Define o tipo de conteúdo atual"""
        if content_type == "upcomingEvents":
            self.current_data = content_type
        elif content_type == "news":
            self.current_data = content_type
        
        self.show_data_list()
    
    def show_data_list(self):
        """Mostra lista de dados para editar/excluir"""
        self.clear_window()
        
        frame = ttk.Frame(self.root)
        frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Obtém os dados corretos
        if self.current_page == "championships":
            if self.current_data == "upcomingEvents":
                data = self.manager.upcomingEvents
                label_text = "Próximos Campeonatos"
            else:
                data = self.manager.news
                label_text = "Notícias"
        elif self.current_page == "members":
            if hasattr(self, '_member_type') and self._member_type == "leadership":
                data = self.manager.leadership
                label_text = "Liderança"
            else:
                data = self.manager.members
                label_text = "Membros"
        elif self.current_page == "robots":
            data = self.manager.robots
            label_text = "Robôs"
        
        label = ttk.Label(frame, text=f"{label_text} ({len(data)} registros)", 
                         font=('Arial', 12, 'bold'))
        label.pack(pady=10)
        
        # Frame para a lista
        list_frame = ttk.Frame(frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Listbox
        listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, font=('Arial', 10))
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        # Popula a lista
        for i, item in enumerate(data):
            display_text = self.get_display_text(item)
            listbox.insert(tk.END, display_text)
        
        # Botões
        if self.current_action in ["edit", "delete"]:
            def on_select_action():
                if listbox.curselection():
                    self.editing_index = listbox.curselection()[0]
                    if self.current_action == "edit":
                        self.show_edit_form()
                    else:
                        self.delete_record()
                else:
                    messagebox.showwarning("Aviso", "Selecione um item!")
            
            ttk.Button(frame, text="Confirmar", command=on_select_action).pack(pady=10, fill=tk.X)
        
        elif self.current_action == "add":
            if self.current_page == "members" and not hasattr(self, '_member_type'):
                def show_member_type():
                    self.show_member_type_menu()
                ttk.Button(frame, text="Próximo", command=show_member_type).pack(pady=10, fill=tk.X)
            else:
                self.show_edit_form()
                return
        
        ttk.Button(frame, text="👈 Voltar", command=self.show_action_menu).pack(pady=10, fill=tk.X)
    
    def show_member_type_menu(self):
        """Menu para escolher entre leadership e members"""
        self.clear_window()
        
        frame = ttk.Frame(self.root)
        frame.pack(pady=40, padx=20, fill=tk.BOTH, expand=True)
        
        label = ttk.Label(frame, text="Qual tipo de membro?", 
                         font=('Arial', 12, 'bold'))
        label.pack(pady=20)
        
        def add_leadership():
            self._member_type = "leadership"
            self.show_edit_form()
        
        def add_member():
            self._member_type = "members"
            self.show_edit_form()
        
        ttk.Button(frame, text="👔 Liderança", command=add_leadership).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="👥 Membros Gerais", command=add_member).pack(pady=10, fill=tk.X)
        ttk.Button(frame, text="👈 Voltar", command=self.show_data_list).pack(pady=10, fill=tk.X)
    
    def get_display_text(self, item: Dict) -> str:
        """Retorna texto para exibição do item"""
        if "title" in item:  # Championships
            return f"{item.get('title', 'Sem título')} ({item.get('date', '')})"
        elif "name" in item:  # Members ou Robots
            return f"{item.get('name', 'Sem nome')} - {item.get('role', item.get('category', ''))}"
        return str(item)
    
    def show_edit_form(self):
        """Mostra formulário de edição/adição"""
        self.clear_window()
        
        frame = ttk.Frame(self.root)
        frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Obtém os dados corretos
        if self.current_page == "championships":
            if self.current_data == "upcomingEvents":
                data_list = self.manager.upcomingEvents
                schema = self.get_schema("upcomingEvents")
            else:
                data_list = self.manager.news
                schema = self.get_schema("news")
        elif self.current_page == "members":
            if hasattr(self, '_member_type') and self._member_type == "leadership":
                data_list = self.manager.leadership
                schema = self.get_schema("leadership")
            else:
                data_list = self.manager.members
                schema = self.get_schema("members")
        elif self.current_page == "robots":
            data_list = self.manager.robots
            schema = self.get_schema("robots")
        
        # Se estamos editando, carrega os dados
        if self.current_action == "edit" and self.editing_index is not None:
            current_record = data_list[self.editing_index]
            title = f"Editando: {self.get_display_text(current_record)}"
        else:
            current_record = None
            title = "Adicionando novo registro"
        
        label = ttk.Label(frame, text=title, font=('Arial', 12, 'bold'))
        label.pack(pady=10)
        
        # Canvas com scrollbar para o formulário
        canvas = tk.Canvas(frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Cria campos do formulário
        entries = {}
        for field in schema:
            field_name = field["name"]
            field_type = field["type"]
            
            ttk.Label(scrollable_frame, text=field["label"] + ":", 
                     font=('Arial', 10)).pack(anchor=tk.W, pady=5, padx=5)
            
            if field_type == "text":
                entry = ttk.Entry(scrollable_frame, width=50)
                entry.pack(fill=tk.X, padx=5, pady=5)
            elif field_type == "textarea":
                entry = tk.Text(scrollable_frame, height=4, width=50, wrap=tk.WORD)
                entry.pack(fill=tk.X, padx=5, pady=5)
            elif field_type == "array":
                entry = tk.Text(scrollable_frame, height=6, width=50, wrap=tk.WORD)
                entry.insert(tk.END, "Digite cada item em uma linha")
                entry.pack(fill=tk.X, padx=5, pady=5)
            
            entries[field_name] = entry
            
            # Carrega valor anterior se estiver editando
            if current_record and field_name in current_record:
                value = current_record[field_name]
                if field_type == "array":
                    entry.delete("1.0", tk.END)
                    entry.insert(tk.END, "\n".join(value))
                elif isinstance(entry, tk.Text):
                    entry.insert(tk.END, str(value))
                else:
                    entry.insert(0, str(value))
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Botões de ação
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10, padx=20, fill=tk.X)
        
        def save_record():
            new_record = {}
            for field_name, entry_widget in entries.items():
                field_schema = next(f for f in schema if f["name"] == field_name)
                
                if field_schema["type"] == "array":
                    value = entry_widget.get("1.0", tk.END).strip().split("\n")
                    value = [v.strip() for v in value if v.strip()]
                elif isinstance(entry_widget, tk.Text):
                    value = entry_widget.get("1.0", tk.END).strip()
                else:
                    value = entry_widget.get().strip()
                
                new_record[field_name] = value
            
            # Valida campos obrigatórios
            if not all(new_record.get(f["name"]) for f in schema if f.get("required", True)):
                messagebox.showwarning("Aviso", "Preencha todos os campos obrigatórios!")
                return
            
            # Adiciona ou atualiza
            if self.current_action == "add":
                new_record["id"] = self.manager.get_next_id(data_list)
                data_list.append(new_record)
            elif self.current_action == "edit":
                new_record["id"] = data_list[self.editing_index]["id"]
                data_list[self.editing_index] = new_record
            
            # Salva
            self.save_data()
            messagebox.showinfo("Sucesso", "Registro salvo com sucesso!")
            self.show_action_menu()
        
        ttk.Button(button_frame, text="💾 Salvar", command=save_record).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        ttk.Button(button_frame, text="👈 Voltar", command=self.show_data_list).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def delete_record(self):
        """Exclui um registro"""
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este registro?"):
            if self.current_page == "championships":
                if self.current_data == "upcomingEvents":
                    del self.manager.upcomingEvents[self.editing_index]
                else:
                    del self.manager.news[self.editing_index]
            elif self.current_page == "members":
                if hasattr(self, '_member_type') and self._member_type == "leadership":
                    del self.manager.leadership[self.editing_index]
                else:
                    del self.manager.members[self.editing_index]
            elif self.current_page == "robots":
                del self.manager.robots[self.editing_index]
            
            self.save_data()
            messagebox.showinfo("Sucesso", "Registro excluído com sucesso!")
            self.show_action_menu()
    
    def save_data(self):
        """Salva todos os dados"""
        self.manager.save_json("upcomingEvents.json", self.manager.upcomingEvents)
        self.manager.save_json("news.json", self.manager.news)
        self.manager.save_json("leadership.json", self.manager.leadership)
        self.manager.save_json("members.json", self.manager.members)
        self.manager.save_json("robots.json", self.manager.robots)
    
    def get_schema(self, data_type: str) -> List[Dict]:
        """Retorna o schema de um tipo de dados"""
        schemas = {
            "upcomingEvents": [
                {"name": "title", "label": "Título do Evento", "type": "text", "required": True},
                {"name": "date", "label": "Data (ex: 15-17 de Junho, 2026)", "type": "text", "required": True},
                {"name": "location", "label": "Localização", "type": "text", "required": True},
                {"name": "category", "label": "Categoria", "type": "text", "required": True},
                {"name": "status", "label": "Status (ex: Inscrições Abertas)", "type": "text", "required": True},
            ],
            "news": [
                {"name": "title", "label": "Título da Notícia", "type": "text", "required": True},
                {"name": "date", "label": "Data (ex: 15 de Abril, 2026)", "type": "text", "required": True},
                {"name": "excerpt", "label": "Resumo/Descrição", "type": "textarea", "required": True},
                {"name": "image", "label": "Classe CSS do Gradiente (ex: bg-gradient-to-br from-yellow-600 to-orange-600)", "type": "text", "required": True},
            ],
            "leadership": [
                {"name": "name", "label": "Nome", "type": "text", "required": True},
                {"name": "role", "label": "Cargo (ex: Presidente)", "type": "text", "required": True},
            ],
            "members": [
                {"name": "name", "label": "Nome", "type": "text", "required": True},
                {"name": "role", "label": "Função (ex: Gerente de Projetos)", "type": "text", "required": True},
            ],
            "robots": [
                {"name": "name", "label": "Nome do Robô", "type": "text", "required": True},
                {"name": "category", "label": "Categoria (ex: Combate, Velocidade, Autônomo)", "type": "text", "required": True},
                {"name": "weight", "label": "Peso (ex: 15 kg)", "type": "text", "required": True},
                {"name": "year", "label": "Ano de Criação (ex: 2026)", "type": "text", "required": True},
                {"name": "description", "label": "Descrição", "type": "textarea", "required": True},
                {"name": "features", "label": "Características (uma por linha)", "type": "array", "required": True},
                {"name": "achievements", "label": "Conquistas (uma por linha)", "type": "array", "required": True},
            ],
        }
        return schemas.get(data_type, [])


def main():
    root = tk.Tk()
    app = DataManagerUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
