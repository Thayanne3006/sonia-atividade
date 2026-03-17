from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <h1>Sistema de Projetos Acadêmicos</h1>
                        
    <p>Bem-vindo(a) ao sistema que apresenta projetos desenvolvidos pela aluna.</p>      

    <a href="/sobre/">Sobre</a><br>
    <a href="/projetos/">Projetos</a><br>
    <a href="/contato/">Contato</a>                                    
""")

def sobre(request):
    return HttpResponse("""
    <h1>Sobre o Projeto</h1>
    <p>Este sistema foi criado para apresentar projetos acadêmicos desenvolvidos na disciplina de BACK-END FRAMEWORKS.</P>
    <p>Objetivo: Organizar e divulgar os projetos criados pela aluna.</p>
    <a href="/">Voltar para Home</a>
    """)

def projetos(request):
    return HttpResponse("""
    <h1>Página Projetos da Instituição</h1>


    <table border="1">
        <tr>
            <th>Projeto</th>
            <th>Descrição</th>
        </tr>
        <tr>
            <td>Sistema de Biblioteca</td>
            <td>Controle de livros</td>
        </tr>
        <tr>
            <td>Controle de Estoque</td>
            <td>Gerenciamento de produtos</td>
        </tr>
        <tr>
            <td>Sistema de Cadastro</td>
            <td>Cadastro de usuários</td>
        </tr>
    </table>

    <br>
    <a href="/">Voltar para Home</a>
    """)

def contato(request):
    return HttpResponse("""
    <h1>Contato</h1>

    <p>Email: contato@instituicao.com</p>
    <p>Telefone: (81) 99999-9999</p>
    <p>Instuição: UNINASSAU</P>
    <P>Desenvolvedora: Thayanne Victoria Gomes dos Santos</p>                    

    <a href="/">Voltar para Home</a>
    """)

