from django.shortcuts import render;
from django.http import HttpResponse

def home(request): 
    return HttpResponse(
        """
            <!DOCTYPE html>
            <html lang="pt-BR">
            <head>
                <link rel="preconnect" href="https://fonts.googleapis.com">
                <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap" rel="stylesheet">
                <title>Nome do sistema</title>
                <style>
                    :root {
                        --main-color: oklch(58.6% 0.253 17.585);
                        --bg-color: oklch(20.8% 0.042 265.755);
                        --text-primary: oklch(96.8% 0.007 247.896);
                        --text-secondary: oklch(70.4% 0.04 256.788);
                    }

                    * {
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                    }

                    body {
                        font-family: 'Poppins';
                        font-weight: 400;
                        background-color: var(--bg-color);
                        color: var(--text-secondary);
                    }

                    nav {
                        border-bottom: 1px solid oklch(37.2% 0.044 257.287);
                        & > div {
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        }
                    }

                    .nav-wrapper > a {
                        font-size: 1.5rem;
                        color: var(--main-color);
                        text-decoration: none;
                        font-weight: bold;
                    }

                    .nav-wrapper ul {
                        list-style: none;
                        display: flex;
                        gap: .75rem;
                    }

                    .nav-wrapper li a {
                        text-decoration: none;
                        color: var(--main-color)
                    }

                    .container {
                        padding: 1rem 2rem;
                        margin-inline: auto;
                        max-width: 1280px;
                    }
                    
                    h1 {
                        color: var(--text-primary);
                        font-size: 1.75rem;
                    }
                    
                </style>
            </head>
            <body>
                <nav>
                    <div class="container nav-wrapper">
                        <a href="/">Nome do sistema</a>
                        
                        <ul>
                            <li><a href="about">Sobre</a></li>
                            <li><a href="projects">Projetos</a></li>
                            <li><a href="contact">Contato</a></li>
                        </ul>
                    </div>
                </nav>

                <main class="container">
                    <h1>Nome do sistema</h1>
                    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Asperiores commodi porro nisi illo unde veniam eligendi explicabo. Laboriosam nemo harum natus dolore ipsum voluptatem impedit. Incidunt dignissimos eos totam libero!</p>
                </main>
            </body>
            </html>
        """
    )

def about(req):
    return HttpResponse (
        """
            <!DOCTYPE html>
            <html lang="pt-BR">
            <head>
                <link rel="preconnect" href="https://fonts.googleapis.com">
                <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap" rel="stylesheet">
                <title>Nome do sistema</title>
                <style>
                    :root {
                        --main-color: oklch(58.6% 0.253 17.585);
                        --bg-color: oklch(20.8% 0.042 265.755);
                        --text-primary: oklch(96.8% 0.007 247.896);
                        --text-secondary: oklch(70.4% 0.04 256.788);
                    }

                    * {
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                    }

                    body {
                        font-family: 'Poppins';
                        font-weight: 400;
                        background-color: var(--bg-color);
                        color: var(--text-secondary);
                    }

                    nav {
                        border-bottom: 1px solid oklch(37.2% 0.044 257.287);
                        & > div {
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        }
                    }

                    .nav-wrapper > a {
                        font-size: 1.5rem;
                        color: var(--main-color);
                        text-decoration: none;
                        font-weight: bold;
                    }

                    .nav-wrapper ul {
                        list-style: none;
                        display: flex;
                        gap: .75rem;
                    }

                    .nav-wrapper li a {
                        text-decoration: none;
                        color: var(--main-color)
                    }

                    .container {
                        padding: 1rem 2rem;
                        margin-inline: auto;
                        max-width: 1280px;
                    }
                    
                    h1 {
                        color: var(--text-primary);
                        font-size: 1.75rem;
                    }

                    footer {
                        margin-bottom: 3rem;
                    }
                    
                    .team-wrapper {
                        margin-top: .75rem;
                        display: flex;
                        flex-direction: column;
                        gap: 6rem;
                    }

                    .person-wrapper {
                        display: flex;
                        animation: show both ease;
                        animation-timeline: view();
                        animation-range: entry;

                        & img {
                            width: 55%;
                        }
                    }

                    .person-infos {
                        margin-left: 1.5rem;
                        max-width: 512px;

                        margin-top: auto;

                        & h3 {
                            color: var(--main-color);
                            font-size: 3rem;
                        }

                        & h5 {
                            color: var(--text-primary);
                            font-size: 1rem;
                            line-height: .75rem;
                        }

                        & span {
                            font-size: .75rem;
                        }

                        & p {
                            margin-top: 2rem;
                        }
                    }

                    .inverse {
                        flex-direction: row-reverse;
                        text-align: right;

                        & .person-infos {
                            margin-left: 0;
                            margin-right: 1.5rem;
                        }
                    }

                    @keyframes show {
                        0% {
                            opacity: 0;
                            transform: scale(0.3);
                        }
                        100% {
                            opacity: 1;
                            transform: scale(1);
                        }
                    }
                    
                </style>
            </head>
            <body>
                <nav>
                    <div class="container nav-wrapper">
                        <a href="/">Nome do sistema</a>
                        
                        <ul>
                            <li><a href="about">Sobre</a></li>
                            <li><a href="projects">Projetos</a></li>
                            <li><a href="contact">Contato</a></li>
                        </ul>
                    </div>
                </nav>

                <main class="container">
                    <h1>Sobre o projeto</h1>
                    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Asperiores commodi porro nisi illo unde veniam eligendi explicabo. Laboriosam nemo harum natus dolore ipsum voluptatem impedit. Incidunt dignissimos eos totam libero!</p>
                    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Asperiores commodi porro nisi illo unde veniam eligendi explicabo. Laboriosam nemo harum natus dolore ipsum voluptatem impedit. Incidunt dignissimos eos totam libero!</p>
                    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Asperiores commodi porro nisi illo unde veniam eligendi explicabo. Laboriosam nemo harum natus dolore ipsum voluptatem impedit. Incidunt dignissimos eos totam libero!</p>
                    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Asperiores commodi porro nisi illo unde veniam eligendi explicabo. Laboriosam nemo harum natus dolore ipsum voluptatem impedit. Incidunt dignissimos eos totam libero!</p>
                    <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Asperiores commodi porro nisi illo unde veniam eligendi explicabo. Laboriosam nemo harum natus dolore ipsum voluptatem impedit. Incidunt dignissimos eos totam libero!</p>
                </main>
                <footer class="container">
                    <h1>Equipe</h1>
                    <div class="team-wrapper">
                        <div class="person-wrapper">
                            <img src="https://static.vecteezy.com/system/resources/previews/013/360/247/non_2x/default-avatar-photo-icon-social-media-profile-sign-symbol-vector.jpg" alt="Perfil">
                            <div class="person-infos">
                                <div>
                                    <h3>Rober</h3>
                                    <h5>19 anos</h5>
                                    <span>Programador de jogos</span>
                                </div>
                                <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Ut eveniet architecto sit aliquam dolorem sunt, aperiam, ducimus corrupti impedit, dicta veniam ad alias repellat! Quos a similique quam sequi reiciendis. Lorem ipsum dolor sit amet, consectetur adipisicing elit. Omnis officiis suscipit autem debitis ratione, aliquam odit quis quia! Fuga explicabo asperiores adipisci voluptate dicta enim beatae laborum quo error natus!</p>
                            </div>
                        </div>
                        <div class="person-wrapper inverse">
                            <img src="https://static.vecteezy.com/system/resources/previews/013/360/247/non_2x/default-avatar-photo-icon-social-media-profile-sign-symbol-vector.jpg" alt="Perfil">
                            <div class="person-infos">
                                <div>
                                    <h3>Rober</h3>
                                    <h5>19 anos</h5>
                                    <span>Programador de jogos</span>
                                </div>
                                <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Ut eveniet architecto sit aliquam dolorem sunt, aperiam, ducimus corrupti impedit, dicta veniam ad alias repellat! Quos a similique quam sequi reiciendis. Lorem ipsum dolor sit amet, consectetur adipisicing elit. Omnis officiis suscipit autem debitis ratione, aliquam odit quis quia! Fuga explicabo asperiores adipisci voluptate dicta enim beatae laborum quo error natus!</p>
                            </div>
                        </div>
                        <div class="person-wrapper">
                            <img src="https://static.vecteezy.com/system/resources/previews/013/360/247/non_2x/default-avatar-photo-icon-social-media-profile-sign-symbol-vector.jpg" alt="Perfil">
                            <div class="person-infos">
                                <div>
                                    <h3>Rober</h3>
                                    <h5>19 anos</h5>
                                    <span>Programador de jogos</span>
                                </div>
                                <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Ut eveniet architecto sit aliquam dolorem sunt, aperiam, ducimus corrupti impedit, dicta veniam ad alias repellat! Quos a similique quam sequi reiciendis. Lorem ipsum dolor sit amet, consectetur adipisicing elit. Omnis officiis suscipit autem debitis ratione, aliquam odit quis quia! Fuga explicabo asperiores adipisci voluptate dicta enim beatae laborum quo error natus!</p>
                            </div>
                        </div>
                        <div class="person-wrapper inverse">
                            <img src="https://static.vecteezy.com/system/resources/previews/013/360/247/non_2x/default-avatar-photo-icon-social-media-profile-sign-symbol-vector.jpg" alt="Perfil">
                            <div class="person-infos">
                                <div>
                                    <h3>Rober</h3>
                                    <h5>19 anos</h5>
                                    <span>Programador de jogos</span>
                                </div>
                                <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Ut eveniet architecto sit aliquam dolorem sunt, aperiam, ducimus corrupti impedit, dicta veniam ad alias repellat! Quos a similique quam sequi reiciendis. Lorem ipsum dolor sit amet, consectetur adipisicing elit. Omnis officiis suscipit autem debitis ratione, aliquam odit quis quia! Fuga explicabo asperiores adipisci voluptate dicta enim beatae laborum quo error natus!</p>
                            </div>
                        </div>
                    </div>
                </footer>
            </body>
            </html>
        """
    )

def projects(req):
    return HttpResponse (
        """
            <!DOCTYPE html>
            <html lang="pt-BR">
            <head>
                <link rel="preconnect" href="https://fonts.googleapis.com">
                <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap" rel="stylesheet">
                <title>Nome do sistema</title>
                <link rel="stylesheet" href="path/to/font-awesome/css/font-awesome.min.css">
                <style>
                    :root {
                        --main-color: oklch(58.6% 0.253 17.585);
                        --bg-color: oklch(20.8% 0.042 265.755);
                        --text-primary: oklch(96.8% 0.007 247.896);
                        --text-secondary: oklch(70.4% 0.04 256.788);
                    }

                    * {
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                    }

                    body {
                        font-family: 'Poppins';
                        font-weight: 400;
                        background-color: var(--bg-color);
                        color: var(--text-secondary);
                    }

                    nav {
                        border-bottom: 1px solid oklch(37.2% 0.044 257.287);
                        & > div {
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        }
                    }

                    .nav-wrapper > a {
                        font-size: 1.5rem;
                        color: var(--main-color);
                        text-decoration: none;
                        font-weight: bold;
                    }

                    .nav-wrapper ul {
                        list-style: none;
                        display: flex;
                        gap: .75rem;
                    }

                    .nav-wrapper li a {
                        text-decoration: none;
                        color: var(--main-color)
                    }

                    .container {
                        padding: 1rem 2rem;
                        margin-inline: auto;
                        max-width: 1280px;
                    }
                    
                    h1 {
                        color: var(--text-primary);
                        font-size: 1.75rem;
                    }

                    table {
                        margin-top: 1rem;
                        width: 100%;
                        text-align: center;

                        & thead {
                            color: var(--main-color);
                            background-color: oklch(37.2% 0.044 257.287);
                        }

                        &  tbody {
                            background-color: oklch(27.9% 0.041 260.031);
                        }

                        & tr {
                            height: 2rem;
                        }
                    }
                    
                </style>
            </head>
            <body>
                <nav>
                    <div class="container nav-wrapper">
                        <a href="/">Nome do sistema</a>
                        
                        <ul>
                            <li><a href="about">Sobre</a></li>
                            <li><a href="projects">Projetos</a></li>
                            <li><a href="contact">Contato</a></li>
                        </ul>
                    </div>
                </nav>

                <main class="container">
                    <h1>Lista de projetos</h1>
                    <table>
                        <thead>
                            <tr>
                                <th>Projeto</th>
                                <th>Descrição</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>Sistema Biblioteca</td>
                                <td>Controle de livros</td>
                            </tr>
                            <tr>
                                <td>Sistema Biblioteca</td>
                                <td>Controle de livros</td>
                            </tr>
                            <tr>
                                <td>Sistema Biblioteca</td>
                                <td>Controle de livros</td>
                            </tr>
                            <tr>
                                <td>Sistema Biblioteca</td>
                                <td>Controle de livros</td>
                            </tr>
                        </tbody>
                    </table>
                </main>
            </body>
            </html>
        """
    )

def contacts(req):
    return HttpResponse (
        """
            <!DOCTYPE html>
            <html lang="pt-BR">
            <head>
                <link rel="preconnect" href="https://fonts.googleapis.com">
                <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;0,800;0,900;1,100;1,200;1,300;1,400;1,500;1,600;1,700;1,800;1,900&display=swap" rel="stylesheet">
                <title>Nome do sistema</title>
                <link rel="stylesheet" href="path/to/font-awesome/css/font-awesome.min.css">
                <style>
                    :root {
                        --main-color: oklch(58.6% 0.253 17.585);
                        --bg-color: oklch(20.8% 0.042 265.755);
                        --text-primary: oklch(96.8% 0.007 247.896);
                        --text-secondary: oklch(70.4% 0.04 256.788);
                    }

                    * {
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                    }

                    body {
                        font-family: 'Poppins';
                        font-weight: 400;
                        background-color: var(--bg-color);
                        color: var(--text-secondary);
                    }

                    nav {
                        border-bottom: 1px solid oklch(37.2% 0.044 257.287);
                        & > div {
                            display: flex;
                            justify-content: space-between;
                            align-items: center;
                        }
                    }

                    .nav-wrapper > a {
                        font-size: 1.5rem;
                        color: var(--main-color);
                        text-decoration: none;
                        font-weight: bold;
                    }

                    .nav-wrapper ul {
                        list-style: none;
                        display: flex;
                        gap: .75rem;
                    }

                    .nav-wrapper li a {
                        text-decoration: none;
                        color: var(--main-color)
                    }

                    .container {
                        padding: 1rem 2rem;
                        margin-inline: auto;
                        max-width: 1280px;
                    }
                    
                    h1 {
                        color: var(--text-primary);
                        font-size: 1.75rem;
                    }

                    .devs {
                        margin-top: 1rem;
                    }

                    h3 {
                        color: var(--text-primary);
                    }

                    ul {
                        list-style: none;
                    }
                    
                </style>
            </head>
            <body>
                <nav>
                    <div class="container nav-wrapper">
                        <a href="/">Nome do sistema</a>
                        
                        <ul>
                            <li><a href="about">Sobre</a></li>
                            <li><a href="projects">Projetos</a></li>
                            <li><a href="contact">Contato</a></li>
                        </ul>
                    </div>
                </nav>

                <main class="container">
                    <h1>Contato</h1>
                    <div>
                        <p><span>✉️</span> sport@gmail.com</p>
                        <p><span>📞</span> 4002-8922</p>
                        <p>&copy; Fictício Inc.</p>
                        <div class="devs">
                            <h3>Nome dos devs</h3>
                            <ul>
                                <li>Rober</li>
                                <li>Rober</li>
                            </ul>
                        </div>
                    </div>
                </main>
            </body>
            </html>
        """
    )

