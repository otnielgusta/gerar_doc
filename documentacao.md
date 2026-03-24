# 📚 Documentação do Projeto

## Índice

- [__init__.py](#__init__-py)
- [dominio/__init__.py](#dominio-__init__-py)
- [dominio/comandos/webhook.py](#dominio-comandos-webhook-py)
- [dominio/comandos/__init__.py](#dominio-comandos-__init__-py)
- [dominio/objetos_de_valor/webhook.py](#dominio-objetos_de_valor-webhook-py)
- [dominio/objetos_de_valor/__init__.py](#dominio-objetos_de_valor-__init__-py)
- [dominio/entidades/webhook.py](#dominio-entidades-webhook-py)
- [dominio/entidades/__init__.py](#dominio-entidades-__init__-py)
- [dominio/agregados/webhook.py](#dominio-agregados-webhook-py)
- [dominio/agregados/__init__.py](#dominio-agregados-__init__-py)
- [servicos/visualizadores.py](#servicos-visualizadores-py)
- [servicos/executores.py](#servicos-executores-py)
- [servicos/__init__.py](#servicos-__init__-py)
- [repositorios/definicoes.py](#repositorios-definicoes-py)
- [repositorios/repo_consulta.py](#repositorios-repo_consulta-py)
- [repositorios/__init__.py](#repositorios-__init__-py)
- [repositorios/repo_dominio.py](#repositorios-repo_dominio-py)
- [pontos_de_entrada/webhook.py](#pontos_de_entrada-webhook-py)
- [pontos_de_entrada/__init__.py](#pontos_de_entrada-__init__-py)
- [pontos_de_entrada/htmx/webhook.py](#pontos_de_entrada-htmx-webhook-py)
- [pontos_de_entrada/schemas/webhook.py](#pontos_de_entrada-schemas-webhook-py)

---

# __init__.py

```python

```

_Tokens: 0_

---

# dominio/__init__.py

```python

```

_Tokens: 0_

---

# dominio/comandos/webhook.py

```python
from dataclasses import dataclass, field
from typing import Optional

from beartype import beartype

from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from contextos_de_negocio.integracoes.dominio.objetos_de_valor import (
    EtapaDeIntegracao,
    ContextoDeIntegracaoAuditoria,
)
from libs.auditoria.dominio.objetos_de_valor.auditoria import (
    ContextoDaAuditoria,
    OperacaoExecutada,
    SubEtapaAuditoria,
)
from libs.ddd.dominio import Comando
from libs.tipos_basicos.identificadores import IdDeEntidade
from libs.tipos_basicos.internet import Url, Headers
from libs.tipos_basicos.texto import Nome


@beartype
@dataclass(frozen=True)
class CadastrarWebhook(Comando):
    nome: Nome
    url: Url
    evento: EventoDeWebhook
    ativo: bool
    headers: Optional[Headers]

    auditoria: ContextoDaAuditoria = field(
        default_factory=lambda: ContextoDaAuditoria(
            operacao=OperacaoExecutada.criar,
            etapa=EtapaDeIntegracao.cadastrar_webhook,
            subetapa=SubEtapaAuditoria.cadastrar_webhook,
            contexto=ContextoDeIntegracaoAuditoria.webhook,
        ),
        metadata={"excluir_da_auditoria": True},
    )


@beartype
@dataclass(frozen=True)
class EditarWebhook(Comando):
    id: IdDeEntidade
    nome: Optional[Nome]
    url: Optional[Url]
    evento: Optional[EventoDeWebhook]
    ativo: Optional[bool]
    headers: Optional[Headers]

    auditoria: ContextoDaAuditoria = field(
        default_factory=lambda: ContextoDaAuditoria(
            operacao=OperacaoExecutada.editar,
            etapa=EtapaDeIntegracao.editar_webhook,
            subetapa=SubEtapaAuditoria.editar_webhook,
            contexto=ContextoDeIntegracaoAuditoria.webhook,
        ),
        metadata={"excluir_da_auditoria": True},
    )


@beartype
@dataclass(frozen=True)
class RemoverWebhook(Comando):
    id: IdDeEntidade

    auditoria: ContextoDaAuditoria = field(
        default_factory=lambda: ContextoDaAuditoria(
            operacao=OperacaoExecutada.remover,
            etapa=EtapaDeIntegracao.remover_webhook,
            subetapa=SubEtapaAuditoria.remover_webhook,
            contexto=ContextoDeIntegracaoAuditoria.webhook,
        ),
        metadata={"excluir_da_auditoria": True},
    )


@beartype
@dataclass(frozen=True)
class AtualizarCadastrosDeWebhookNoRedis(Comando):
    pass

```

_Tokens: 670_

---

# dominio/comandos/__init__.py

```python

```

_Tokens: 0_

---

# dominio/objetos_de_valor/webhook.py

```python
from enum import StrEnum

# TODO - Mapear os eventos de gerenciamento_de_webhook


class EventoDeWebhook(StrEnum):
    MARCACAO_CRIADA = "MarcacaoCriada"
    EMPREGADO_DEMITIDO = "EmpregadoDemitido"
    EMPREGADO_CRIADO = "EmpregadoCriado"
    EMPREGADO_ATUALIZADO = "EmpregadoAtualizado"
    EMPREGADO_READMITIDO = "EmpregadoReadmitido"

```

_Tokens: 108_

---

# dominio/objetos_de_valor/__init__.py

```python

```

_Tokens: 0_

---

# dominio/entidades/webhook.py

```python
from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

from bson import ObjectId

from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from libs.tipos_basicos.identificadores import IdUsuario, IdDeEmpresa, IdDeEntidade
from libs.tipos_basicos.internet import Url, Headers
from libs.tipos_basicos.texto import Nome


@dataclass
class Webhook:
    nome: Nome
    id_empresa: IdDeEmpresa
    url: Url
    evento: EventoDeWebhook
    ativo: bool

    criado_em: datetime
    ultima_modificacao_em: datetime
    criado_por: IdUsuario
    ultima_modificacao_por: IdUsuario

    headers: Optional[Headers]

    id: Optional[IdDeEntidade] = None

    precisa_escrever: bool = False

    @classmethod
    def criar_novo_registro(
        cls,
        nome: Nome,
        id_empresa: IdDeEmpresa,
        url: Url,
        evento: EventoDeWebhook,
        ativo: bool,
        criado_por: ObjectId,
        headers: Optional[Headers],
        ultima_modificacao_por: ObjectId,
    ) -> Webhook:
        agora = datetime.now(timezone.utc)
        id_webhook = str(uuid.uuid4())

        return cls(
            nome=nome,
            id=IdDeEntidade(id_webhook),
            id_empresa=id_empresa,
            url=url,
            evento=evento,
            ativo=ativo,
            criado_em=agora,
            ultima_modificacao_em=agora,
            criado_por=IdUsuario(criado_por),
            headers=headers,
            ultima_modificacao_por=IdUsuario(ultima_modificacao_por),
            precisa_escrever=True,
        )

    def atualizar(
        self,
        nome: Optional[Nome],
        url: Optional[Url],
        evento: Optional[EventoDeWebhook],
        ativo: Optional[bool],
        ultima_modificacao_por: IdUsuario,
        headers: Optional[Headers],
    ):
        if nome:
            self.nome = nome
        if url:
            self.url = url
        if evento:
            self.evento = evento
        if ativo is not None:
            self.ativo = ativo
        if headers:
            self.headers = headers

        self.ultima_modificacao_em = datetime.now(timezone.utc)
        self.ultima_modificacao_por = ultima_modificacao_por

        self.precisa_escrever = True

    def para_cache(self):
        return {
            "id": str(self.id),
            "id_empresa": str(self.id_empresa),
            "nome": self.nome,
            "url": self.url,
            "evento": self.evento.value,
            "ativo": self.ativo,
            "headers": self.headers,
        }

```

_Tokens: 646_

---

# dominio/entidades/__init__.py

```python

```

_Tokens: 0_

---

# dominio/agregados/webhook.py

```python
from dataclasses import dataclass
from typing import Optional

from contextos_de_negocio.excecoes import ErroDeRegraDeNegocio
from contextos_de_negocio.gerenciamento_de_webhook.dominio.entidades.webhook import (
    Webhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from libs.ddd.dominio import Agregado
from libs.tipos_basicos.identificadores import IdUsuario, IdDeEmpresa, IdDeEntidade
from libs.tipos_basicos.internet import Url, Headers
from libs.tipos_basicos.texto import Nome


@dataclass
class OrquestradorDeWebhooks(Agregado):
    id_empresa: IdDeEmpresa
    webhooks: list[Webhook]

    @dataclass
    class JaExisteWebhookCadastradoComEsseEventoEURL(ErroDeRegraDeNegocio):
        pass

    @dataclass
    class NaoEhPossivelAlterarUmWebhookParaUmaURLEEventoJaCadastrados(
        ErroDeRegraDeNegocio
    ):
        pass

    @dataclass
    class NaoExisteWebhookComOIdInformado(ErroDeRegraDeNegocio):
        pass

    def __post_init__(self):
        self.eventos = []

    def criar_novo_registro(
        self,
        nome: Nome,
        id_empresa: IdDeEmpresa,
        url: Url,
        evento: EventoDeWebhook,
        ativo: bool,
        criado_por: IdUsuario,
        ultima_modificacao_por: IdUsuario,
        headers: Optional[Headers] = None,
    ) -> Webhook:
        existe_webhook_com_mesma_url_e_evento = any(
            webhook.url == url and webhook.evento == evento for webhook in self.webhooks
        )
        if existe_webhook_com_mesma_url_e_evento:
            raise self.JaExisteWebhookCadastradoComEsseEventoEURL(
                "Já existe um webhook cadastrado para essa empresa com a mesma URL e evento"
            )

        novo_webhook = Webhook.criar_novo_registro(
            nome=nome,
            id_empresa=id_empresa,
            url=url,
            evento=evento,
            ativo=ativo,
            criado_por=criado_por,
            ultima_modificacao_por=ultima_modificacao_por,
            headers=headers,
        )

        self.webhooks.append(novo_webhook)

        return novo_webhook

    def consultar_por_id(self, id_webhook: IdDeEntidade) -> Webhook:
        for webhook in self.webhooks:
            if webhook.id == id_webhook:
                return webhook

        raise self.NaoExisteWebhookComOIdInformado(
            "Não existe um webhook cadastrado com o ID informado"
        )

    def atualizar_webhook_por_id(
        self,
        id_webhook: IdDeEntidade,
        nome: Optional[Nome],
        url: Optional[Url],
        evento: Optional[EventoDeWebhook],
        ativo: Optional[bool],
        ultima_modificacao_por: IdUsuario,
        headers: Optional[Headers],
    ):
        webhook = self.consultar_por_id(id_webhook)

        self._validar_se_existe_webhook_com_mesma_url_e_evento(
            webhook=webhook,
            nova_url=url if url else webhook.url,
            novo_evento=evento if evento else webhook.evento,
        )

        webhook.atualizar(
            nome=nome,
            url=url,
            evento=evento,
            ativo=ativo,
            ultima_modificacao_por=ultima_modificacao_por,
            headers=headers,
        )

    def _validar_se_existe_webhook_com_mesma_url_e_evento(
        self,
        webhook: Webhook,
        novo_evento: EventoDeWebhook,
        nova_url: Url,
    ):
        for outro_webhook in self.webhooks:
            existe_webhook_com_mesma_url_e_evento = (
                outro_webhook.id != webhook.id
                and outro_webhook.url == nova_url
                and outro_webhook.evento == novo_evento
            )
            if existe_webhook_com_mesma_url_e_evento:
                raise self.NaoEhPossivelAlterarUmWebhookParaUmaURLEEventoJaCadastrados(
                    "Já existe um outro webhook cadastrado para essa empresa com a mesma URL e evento"
                )

```

_Tokens: 976_

---

# dominio/agregados/__init__.py

```python

```

_Tokens: 0_

---

# servicos/visualizadores.py

```python
from typing import Iterator, Optional
from uuid import UUID

from aplicacao.banco_de_dados.modelos.webhook import RegistroDeWebhook
from contextos_de_negocio.gerenciamento_de_webhook.pontos_de_entrada.schemas.webhook import (
    WebhookResposta,
)
from contextos_de_negocio.gerenciamento_de_webhook.repositorios.definicoes import (
    RepositoriosDeWebhook,
)
from libs.executores.unidade_de_trabalho import (
    UnidadeDeTrabalhoAbstrata,
    UnidadeDeTrabalhoSemUsuario,
)
from libs.visualizador.filtros import Pesquisa, PesquisaResultado


def montar_resposta_webhooks(
    webhooks: Iterator[RegistroDeWebhook], pesquisa: Pesquisa, total: int
) -> PesquisaResultado[WebhookResposta]:
    return PesquisaResultado(
        total=total,
        itens=[
            WebhookResposta(
                nome=e.nome,
                id=str(e.id),
                id_empresa=str(e.id_empresa),
                url=e.url,
                evento=e.evento,
                ativo=e.ativo,
                criado_em=e.criado_em,
                headers=e.headers,
                criado_por=str(e.criado_por),
                ultima_modificacao_por=str(e.ultima_modificacao_por),
                ultima_modificacao_em=e.ultima_modificacao_em,
            )
            for e in webhooks
        ],
        por_pagina=pesquisa.paginacao.por_pagina,
        pagina=pesquisa.paginacao.pagina,
        filtros=[filtro.rotulo_publico for filtro in pesquisa.filtros],
        ordenacao=[ordenacao.rotulo_publico for ordenacao in pesquisa.ordenacao],
    )


def buscar_webhooks_de_empresa(
    uow: UnidadeDeTrabalhoAbstrata, pesquisa: Pesquisa
) -> PesquisaResultado[WebhookResposta]:
    with uow(RepositoriosDeWebhook):
        (
            webhooks_da_empresa,
            total,
        ) = uow.repo_de_consulta.consultar_por_id_empresa(
            pesquisa=pesquisa, id_empresa=uow.usuario.id_empresa
        )

    return montar_resposta_webhooks(webhooks_da_empresa, pesquisa, total)


def buscar_todos_os_webhooks(
    uow: UnidadeDeTrabalhoSemUsuario, pesquisa: Pesquisa
) -> PesquisaResultado[WebhookResposta]:
    with uow(RepositoriosDeWebhook) as uow:
        (
            webhooks,
            total,
        ) = uow.repo_de_consulta.consultar_todos(pesquisa=pesquisa)

    return montar_resposta_webhooks(webhooks, pesquisa, total)


def buscar_webhook_por_id(
    uow: UnidadeDeTrabalhoAbstrata, id_webhook: UUID
) -> Optional[WebhookResposta]:
    with uow(RepositoriosDeWebhook) as uow:
        consulta = uow.repo_de_consulta.consultar_por_id(id_webhook)

        if consulta is None:
            return None

        return WebhookResposta(
            nome=consulta.nome,
            id=str(consulta.id),
            id_empresa=str(consulta.id_empresa),
            url=consulta.url,
            evento=consulta.evento,
            ativo=consulta.ativo,
            criado_em=consulta.criado_em,
            criado_por=str(consulta.criado_por),
            ultima_modificacao_por=str(consulta.ultima_modificacao_por),
            ultima_modificacao_em=consulta.ultima_modificacao_em,
            headers=consulta.headers,
        )

```

_Tokens: 776_

---

# servicos/executores.py

```python
from contextos_de_negocio.gerenciamento_de_webhook.dominio.agregados.webhook import (
    OrquestradorDeWebhooks,
)
from contextos_de_negocio.gerenciamento_de_webhook.dominio.comandos.webhook import (
    CadastrarWebhook,
    EditarWebhook,
    RemoverWebhook,
    AtualizarCadastrosDeWebhookNoRedis,
)
from contextos_de_negocio.gerenciamento_de_webhook.repositorios.definicoes import (
    RepositoriosDeWebhook,
)
from libs.executores.unidade_de_trabalho import UnidadeDeTrabalhoAbstrata
from libs.tipos_basicos.identificadores import IdDeEmpresa, IdUsuario


def cadastrar_webhook(
    mensagem: CadastrarWebhook,
    uow: UnidadeDeTrabalhoAbstrata,
):
    """
    Cadastra um webhook para um evento de integração de uma empresa
    """

    with uow(RepositoriosDeWebhook) as uow:
        usuario = IdUsuario(uow.usuario.id)
        id_empresa = IdDeEmpresa(uow.usuario.id_empresa)

        webhooks_cadastrados: OrquestradorDeWebhooks = (
            uow.repo_dominio.consultar_por_id_empresa(id_empresa)
        )

        webhooks_cadastrados.criar_novo_registro(
            nome=mensagem.nome,
            id_empresa=id_empresa,
            url=mensagem.url,
            evento=mensagem.evento,
            ativo=mensagem.ativo,
            criado_por=usuario,
            ultima_modificacao_por=usuario,
            headers=mensagem.headers,
        )

        uow.repo_dominio.adicionar(webhooks_cadastrados)
        uow.commit()


def editar_webhook(
    mensagem: EditarWebhook,
    uow: UnidadeDeTrabalhoAbstrata,
) -> str:
    """
    Ativa ou desativa um webhook
    """
    id_webhook = mensagem.id
    with uow(RepositoriosDeWebhook) as uow:
        webhooks_cadastrados: OrquestradorDeWebhooks = uow.repo_dominio.consultar_por_id(
            id_webhook
        )

        webhooks_cadastrados.atualizar_webhook_por_id(
            id_webhook=id_webhook,
            nome=mensagem.nome,
            url=mensagem.url,
            evento=mensagem.evento,
            ativo=mensagem.ativo,
            ultima_modificacao_por=IdUsuario(uow.usuario.id),
            headers=mensagem.headers,
        )

        uow.repo_dominio.atualizar(webhooks_cadastrados)
        uow.commit()

    return id_webhook


def remover_webhook(
    mensagem: RemoverWebhook,
    uow: UnidadeDeTrabalhoAbstrata,
):
    """
    Remove um webhook por id
    """
    with uow(RepositoriosDeWebhook) as uow:
        uow.repo_dominio.remover_webhook_por_id(mensagem.id)
        uow.commit()


def atualizar_cadastros_de_webhook_no_redis(
    mensagem: AtualizarCadastrosDeWebhookNoRedis,
    uow: UnidadeDeTrabalhoAbstrata,
):
    """
    Atualiza os cadastros de webhooks no cache
    """
    with uow(RepositoriosDeWebhook) as uow:
        uow.repo_dominio.cachear_todos_os_cadastros()
        uow.commit()

```

_Tokens: 756_

---

# servicos/__init__.py

```python

```

_Tokens: 0_

---

# repositorios/definicoes.py

```python
from contextos_de_negocio.gerenciamento_de_webhook.repositorios.repo_consulta import (
    RepoConsultaWebhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.repositorios.repo_dominio import (
    RepoDominioWebhook,
)
from libs.executores.unidade_de_trabalho import Repositorios


RepositoriosDeWebhook = Repositorios(
    repo_dominio=RepoDominioWebhook,
    repo_de_consulta=RepoConsultaWebhook,
    serializador=None,
    repo_de_integracao=None,
)

```

_Tokens: 122_

---

# repositorios/repo_consulta.py

```python
from typing import Tuple, Iterator
from uuid import UUID

from bson import ObjectId

from aplicacao.banco_de_dados.modelos.webhook import RegistroDeWebhook
from libs.ddd.repositorio import RepositorioConsulta
from libs.visualizador.filtros import Pesquisa
from libs.visualizador.sql_alchemy import (
    aplicar_ordenacao,
    aplicar_filtros,
    aplicar_paginacao,
)


class RepoConsultaWebhook(RepositorioConsulta):
    def consultar_por_id_empresa(
        self, pesquisa: Pesquisa, id_empresa: ObjectId
    ) -> Tuple[Iterator[RegistroDeWebhook], int]:
        consulta = self.sessao.query(RegistroDeWebhook).filter(
            RegistroDeWebhook.id_empresa == id_empresa
        )

        consulta = aplicar_ordenacao(consulta, pesquisa.ordenacao)

        consulta = aplicar_filtros(
            consulta,
            pesquisa.filtros,
        )

        total, itens = aplicar_paginacao(
            sessao=self.sessao, consulta=consulta, paginacao=pesquisa.paginacao
        )

        return itens, total

    def consultar_todos(
        self, pesquisa: Pesquisa
    ) -> Tuple[Iterator[RegistroDeWebhook], int]:
        consulta = self.sessao.query(RegistroDeWebhook)

        consulta = aplicar_ordenacao(consulta, pesquisa.ordenacao)

        consulta = aplicar_filtros(
            consulta,
            pesquisa.filtros,
        )

        total, itens = aplicar_paginacao(
            sessao=self.sessao, consulta=consulta, paginacao=pesquisa.paginacao
        )

        return itens, total

    def consultar_por_id(self, id_webhook: UUID) -> RegistroDeWebhook:
        return self.sessao.query(RegistroDeWebhook).get(id_webhook)

```

_Tokens: 388_

---

# repositorios/__init__.py

```python

```

_Tokens: 0_

---

# repositorios/repo_dominio.py

```python
import json
from collections import defaultdict
from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from aplicacao.banco_de_dados.modelos.webhook import RegistroDeWebhook
from contextos_de_negocio.excecoes import ErroDeRegraDeNegocio
from contextos_de_negocio.gerenciamento_de_webhook.dominio.agregados.webhook import (
    OrquestradorDeWebhooks,
)
from contextos_de_negocio.gerenciamento_de_webhook.dominio.entidades.webhook import (
    Webhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from libs.ddd.repositorio import RepositorioDominio
from libs.gerenciador_de_cache.portas import GerenciadorDeCache
from libs.tipos_basicos.identificadores import IdDeEmpresa, IdDeEntidade
from libs.tipos_basicos.internet import Url
from libs.tipos_basicos.texto import Nome


class RepoDominioWebhook(RepositorioDominio):
    CHAVE_CACHE = "webhooks_cadastrados"

    @dataclass
    class NaoExisteWebhookComOIdInformado(ErroDeRegraDeNegocio):
        status_code: int = 400
        detail: str = "Não existe webhook com o id informado"

    def _montar_valor_cache(self, valor_cache: str) -> Optional[dict]:
        if not valor_cache:
            return None

        return json.loads(valor_cache)

    def cachear_todos_os_cadastros(self):
        if not isinstance(self.gerenciador_de_cache, GerenciadorDeCache):
            self.gerenciador_de_cache = self.gerenciador_de_cache()

        cadastros = self.sessao.query(RegistroDeWebhook).all()
        cadastros_de_webhook = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
        for cadastro in cadastros:
            id_empresa = str(cadastro.id_empresa)
            evento = cadastro.evento
            id_webhook = str(cadastro.id)
            cadastros_de_webhook[id_empresa][evento][id_webhook] = {
                "id": id_webhook,
                "id_empresa": id_empresa,
                "nome": cadastro.nome,
                "url": cadastro.url,
                "evento": evento,
                "ativo": cadastro.ativo,
                "headers": cadastro.headers,
            }

        self.gerenciador_de_cache.salvar_por_chave(
            chave=self.CHAVE_CACHE, valor=json.dumps(cadastros_de_webhook)
        )

    def consultar_por_id_empresa(self, id_empresa: IdDeEmpresa) -> OrquestradorDeWebhooks:
        registros = self.sessao.query(RegistroDeWebhook).filter(
            RegistroDeWebhook.id_empresa == id_empresa
        )

        webhooks = [
            Webhook(
                nome=Nome(registro.nome),
                id=IdDeEntidade(str(registro.id)),
                id_empresa=IdDeEmpresa(registro.id_empresa),
                url=Url(registro.url),
                evento=EventoDeWebhook(registro.evento),
                headers=registro.headers,
                ativo=registro.ativo,
                criado_em=registro.criado_em,
                ultima_modificacao_em=registro.ultima_modificacao_em,
                criado_por=registro.criado_por,
                ultima_modificacao_por=registro.ultima_modificacao_por,
            )
            for registro in registros
        ]

        return OrquestradorDeWebhooks(id_empresa=id_empresa, webhooks=webhooks)

    def _atualizar(self, agregado: OrquestradorDeWebhooks):
        self._salvar(agregado)

    def consultar_por_id(self, id_webhook: UUID) -> OrquestradorDeWebhooks:
        registro = self.sessao.query(RegistroDeWebhook).get(id_webhook)

        if not registro:
            raise self.NaoExisteWebhookComOIdInformado()

        return self.consultar_por_id_empresa(IdDeEmpresa(registro.id_empresa))

    def _salvar(self, agregado: OrquestradorDeWebhooks):
        for webhook in agregado.webhooks:
            if webhook.precisa_escrever:
                self.sessao.merge(
                    RegistroDeWebhook(
                        nome=webhook.nome,
                        id=webhook.id,
                        id_empresa=webhook.id_empresa,
                        url=webhook.url,
                        evento=webhook.evento.value,
                        ativo=webhook.ativo,
                        criado_em=webhook.criado_em,
                        headers=webhook.headers,
                        ultima_modificacao_em=webhook.ultima_modificacao_em,
                        criado_por=webhook.criado_por,
                        ultima_modificacao_por=webhook.ultima_modificacao_por,
                    )
                )

        self.cachear_todos_os_cadastros()

    def remover_webhook_por_id(self, id_webhook: UUID):
        registro = self.sessao.query(RegistroDeWebhook).get(id_webhook)

        if not registro:
            raise self.NaoExisteWebhookComOIdInformado()

        # Aqui deletamos o registro e fazemos o flush para garantir que o registro será eliminado
        # da sessão e não será mais acessado na hora de cachear os registros no redis
        self.sessao.delete(registro)
        self.sessao.flush()

        self.cachear_todos_os_cadastros()

```

_Tokens: 1190_

---

# pontos_de_entrada/webhook.py

```python
from fastapi import APIRouter, Depends, Request

from aplicacao.autorizacao import decodificar_token_e_retornar_usuario
from contextos_de_negocio.gerenciamento_de_webhook.dominio.comandos.webhook import (
    CadastrarWebhook,
    EditarWebhook,
    RemoverWebhook,
    AtualizarCadastrosDeWebhookNoRedis,
)
from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.pontos_de_entrada.schemas.webhook import (
    CadastroWebhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.pontos_de_entrada.schemas.webhook import (
    WebhookResposta,
    EditarWebhookPedido,
    EditarWebhookResposta,
)
from contextos_de_negocio.gerenciamento_de_webhook.servicos.visualizadores import (
    buscar_webhooks_de_empresa,
    buscar_todos_os_webhooks,
)
from contextos_de_negocio.integracoes.dominio.objetos_de_valor import (
    EtapaDeIntegracao,
    ContextoDeIntegracaoAuditoria,
)
from libs.auditoria.dominio.objetos_de_valor.auditoria import (
    ContextoDaAuditoria,
    OperacaoExecutada,
    SubEtapaAuditoria,
)
from libs.barramento import (
    bootstrap_pontotel_sankhya,
    bootstrap_pontotel_sankhya_sem_usuario,
    bootstrap_inicial_setup,
)
from libs.executores.unidade_de_trabalho import (
    UnidadeDeTrabalhoSemUsuario,
)
from libs.sentry import SentryHandler
from libs.tipos_basicos.identificadores import IdDeEntidade
from libs.tipos_basicos.internet import Url, Headers
from libs.tipos_basicos.texto import Nome
from libs.tipos_basicos.tipos import UsuarioComIdEmpresa
from libs.utilitarios.verificar_chave_api import verificar_segredo
from libs.visualizador.fast_api import (
    pesquisa,
    PesquisaResultadoResposta,
    Identificacao,
    verificar_tipos,
    OpcoesDeIds,
    OpcoesWebhook,
)
from libs.visualizador.filtros import (
    Pesquisa,
    PesquisaSpec,
    Operador,
    converter_x_para_bool,
    converter_para_enum,
)

TAG_WEBHOOK = "Webhook de integrações"
router = APIRouter(route_class=SentryHandler)


@router.post(
    "/cadastrar-webhook",
    tags=[TAG_WEBHOOK],
    summary="Cadastrar um novo webhook",
    status_code=201,
)
def cadastrar_novo_webhook(
    pedido: CadastroWebhook,
    usuario: UsuarioComIdEmpresa = Depends(decodificar_token_e_retornar_usuario),
):
    """"""
    bus = bootstrap_inicial_setup(usuario=usuario)

    resultado = bus.tratar(
        mensagem=CadastrarWebhook(
            nome=Nome(pedido.nome),
            url=Url(pedido.url),
            ativo=pedido.ativo,
            evento=EventoDeWebhook(pedido.evento),
            headers=Headers(pedido.headers) if pedido.headers else None,
        )
    )

    return resultado


@router.patch(
    "/webhook/{identificador}/{valor_identificador}",
    tags=[TAG_WEBHOOK],
    summary="Editar um webhook cadastrado",
    response_model=EditarWebhookResposta,
)
def editar_webhook(
    pedido: EditarWebhookPedido,
    id_webhook: Identificacao = verificar_tipos(
        tipo_identificador=OpcoesWebhook,
        tipo_do_id=OpcoesDeIds.POSTGRES,
        mapeamento=[],
    ),
    usuario: UsuarioComIdEmpresa = Depends(decodificar_token_e_retornar_usuario),
):
    """"""
    bus = bootstrap_pontotel_sankhya(
        usuario=usuario,
        contexto=ContextoDaAuditoria(
            operacao=OperacaoExecutada.nao_aplica,
            etapa=EtapaDeIntegracao.editar_webhook,
            subetapa=SubEtapaAuditoria.inicializacao,
            contexto=ContextoDeIntegracaoAuditoria.webhook,
        ),
    )

    webhook_id = bus.tratar(
        mensagem=EditarWebhook(
            id=IdDeEntidade(str(id_webhook.valor)),
            nome=Nome(pedido.nome) if pedido.nome else None,
            url=Url(pedido.url) if pedido.url else None,
            evento=EventoDeWebhook(pedido.evento) if pedido.evento else None,
            ativo=pedido.ativo if pedido.ativo is not None else None,
            headers=pedido.headers if pedido.headers else None,
        )
    )

    return EditarWebhookResposta(id_webhook=webhook_id)


@router.get(
    "/webhooks",
    tags=[TAG_WEBHOOK],
    summary="Listar todos os webhooks cadastrados de uma empresa",
    response_model=PesquisaResultadoResposta[WebhookResposta],
)
def listar_webhooks_de_uma_empresa(
    _pesquisa: Pesquisa = pesquisa(
        evento=PesquisaSpec(
            "RegistroDeWebhook.evento",
            lambda x: converter_para_enum(x, EventoDeWebhook),
            [Operador.igual, Operador.em],
        ),
        ativo=PesquisaSpec(
            "RegistroDeWebhook.ativo",
            lambda x: converter_x_para_bool(x),
            [Operador.igual],
        ),
        url=PesquisaSpec(
            "RegistroDeWebhook.url",
            str,
            [Operador.igual],
        ),
    ),
    usuario: UsuarioComIdEmpresa = Depends(decodificar_token_e_retornar_usuario),
):
    """"""
    bus = bootstrap_pontotel_sankhya(
        usuario=usuario,
        autenticar=False,
    )

    return buscar_webhooks_de_empresa(uow=bus.uow, pesquisa=_pesquisa)


@router.delete(
    "/webhook/{identificador}/{valor_identificador}",
    tags=[TAG_WEBHOOK],
    status_code=204,
    summary="Remover um webhook cadastrado no sistema",
)
def remover_um_webhook(
    id_webhook: Identificacao = verificar_tipos(
        tipo_identificador=OpcoesWebhook,
        tipo_do_id=OpcoesDeIds.POSTGRES,
        mapeamento=[],
    ),
    usuario: UsuarioComIdEmpresa = Depends(decodificar_token_e_retornar_usuario),
):
    """"""
    bus = bootstrap_pontotel_sankhya(
        usuario=usuario,
        contexto=ContextoDaAuditoria(
            operacao=OperacaoExecutada.nao_aplica,
            etapa=EtapaDeIntegracao.remover_webhook,
            subetapa=SubEtapaAuditoria.inicializacao,
            contexto=ContextoDeIntegracaoAuditoria.webhook,
        ),
    )

    bus.tratar(
        mensagem=RemoverWebhook(
            id=IdDeEntidade(str(id_webhook.valor)),
        )
    )


@router.get(
    "/obter-todos-webhooks",
    tags=[TAG_WEBHOOK],
    summary="Listar todos os webhooks cadastrados no sistema - De uso interno para Integrador de Webhook.",
    dependencies=[Depends(verificar_segredo)],
    response_model=PesquisaResultadoResposta[WebhookResposta],
)
def listar_todos_os_webhooks(
    _pesquisa: Pesquisa = pesquisa(
        ultima_modificacao_em=PesquisaSpec(
            "RegistroDeWebhook.ultima_modificacao_em",
            str,
            [Operador.maior_igual, Operador.menor_igual],
        ),
    ),
):
    """"""
    uow = UnidadeDeTrabalhoSemUsuario(id_empresa="public")
    return buscar_todos_os_webhooks(uow=uow, pesquisa=_pesquisa)


@router.post(
    "/atualizar-cadastros-no-redis",
    tags=[TAG_WEBHOOK],
    dependencies=[Depends(verificar_segredo)],
    status_code=204,
    description="Webhook exclusivo para poder atualizar os cadastros de webhooks no Redis",
)
async def webhook_para_atualizar_cadastros_no_redis(
    request: Request,
):
    bus = bootstrap_pontotel_sankhya_sem_usuario(
        id_empresa="public",
        autenticar=False,
    )

    bus.tratar(AtualizarCadastrosDeWebhookNoRedis())

```

_Tokens: 1821_

---

# pontos_de_entrada/__init__.py

```python

```

_Tokens: 0_

---

# pontos_de_entrada/htmx/webhook.py

```python
import json
from os.path import abspath, dirname, join
from uuid import UUID

import jinja_partials
from fastapi import APIRouter, Body, Depends, Request, HTTPException
from starlette.templating import Jinja2Templates, _TemplateResponse

from contextos_de_negocio.gerenciamento_de_webhook.dominio.comandos.webhook import (
    EditarWebhook,
    CadastrarWebhook,
    RemoverWebhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.pontos_de_entrada.schemas.webhook import (
    ColunaTabela,
    FiltrosWebhook,
    CabecalhoTabela,
    ConfiguracaoWebhooks,
    ContextoDeRespostaPesquisaWebhooks,
    ConsultaWebhooks,
    ContextoDePaginaInicialWebhooks,
    EditarWebhookForm,
    WebhookParaEscrever,
    StatusWebhook,
    RetornoEscritaWebhook,
    ContextoDeEditarWebhook,
    WebhookComId,
    ContextoFormularioWebhook,
)
from contextos_de_negocio.gerenciamento_de_webhook.servicos.visualizadores import (
    buscar_webhooks_de_empresa,
    buscar_webhook_por_id,
)
from libs.autorizacao.intermediador_seguranca import usuario_autenticado
from libs.autorizacao.modelos import Autenticacao
from libs.barramento import bootstrap_inicial_setup
from libs.tipos_basicos.identificadores import IdDeEntidade
from libs.tipos_basicos.internet import Url, Headers
from libs.tipos_basicos.texto import Nome
from libs.tipos_basicos.tipos import UsuarioComIdEmpresa

router = APIRouter(tags=["Webhooks"], include_in_schema=False)

templates = Jinja2Templates(
    directory=join(dirname(abspath(__file__)), "templates"),
    extensions=["jinja2.ext.loopcontrols"],
)

jinja_partials.register_starlette_extensions(templates)


@router.post("/webhooks/consultar")
def consultar_webhooks(
    request: Request,
    consulta: ConsultaWebhooks = Body(...),
    usuario: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    barramento = bootstrap_inicial_setup(
        usuario=UsuarioComIdEmpresa(
            id=usuario.usuario.id, id_empresa=usuario.usuario.id_empresa
        )
    )

    resultado = buscar_webhooks_de_empresa(
        uow=barramento.uow, pesquisa=consulta.construir_pesquisa()
    )

    contexto = ContextoDeRespostaPesquisaWebhooks(
        request=request,
        dados_formulario=consulta.serializar(),
        resultado=resultado,
        configuracao=ConfiguracaoWebhooks(
            filtros=[filtro.value for filtro in FiltrosWebhook],
            cabecalho=CabecalhoTabela(
                colunas=[
                    ColunaTabela(titulo="Status"),
                    ColunaTabela(titulo="Nome"),
                    ColunaTabela(titulo="Gatilho"),
                    ColunaTabela(titulo="Url receptora"),
                    ColunaTabela(titulo="Data de criação"),
                    ColunaTabela(titulo="Última edição"),
                    ColunaTabela(titulo="Ações"),
                ]
            ),
        ),
        target_do_paginador="#busca_webhook",
    )

    return templates.TemplateResponse(
        "lista_webhooks.html",
        context=contexto.serializar(),
    )


@router.get("/webhooks/pagina_inicial")
def pagina_inicial_webhooks(
    request: Request,
    autenticacao: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    contexto = ContextoDePaginaInicialWebhooks(
        request=request,
        configuracao=ConfiguracaoWebhooks(
            filtros=[filtro.value for filtro in FiltrosWebhook],
            cabecalho=CabecalhoTabela(
                colunas=[
                    ColunaTabela(titulo="Status"),
                    ColunaTabela(titulo="Nome"),
                    ColunaTabela(titulo="Gatilho"),
                    ColunaTabela(titulo="Url receptora"),
                    ColunaTabela(titulo="Data de criação"),
                    ColunaTabela(titulo="Última edição"),
                    ColunaTabela(titulo="Ações"),
                ]
            ),
        ),
    )

    return templates.TemplateResponse(
        "pagina_webhooks.html", context=contexto.serializar()
    )


@router.post("/webhooks/formulario/cadastrar")
def formulario_cadastrar_webhook(
    request: Request,
    autenticacao: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    contexto = ContextoFormularioWebhook(request=request)

    return templates.TemplateResponse(
        "formulario_cadastrar_editar_webhook.html", context=contexto.serializar()
    )


@router.post("/webhooks/formulario/editar")
def formulario_editar_webhook(
    request: Request,
    pedido: EditarWebhookForm = Body(...),
    usuario: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    barramento = bootstrap_inicial_setup(
        usuario=UsuarioComIdEmpresa(
            id=usuario.usuario.id, id_empresa=usuario.usuario.id_empresa
        )
    )

    resultado = buscar_webhook_por_id(uow=barramento.uow, id_webhook=pedido.id_webhook)

    contexto = ContextoDeEditarWebhook(
        request=request,
        webhook=WebhookComId(
            id=UUID(resultado.id),
            nome=resultado.nome,
            evento=resultado.evento,
            url=resultado.url,
            ativo=resultado.ativo,
            headers=json.dumps(resultado.headers) if resultado.headers else None,
        ),
    )
    return templates.TemplateResponse(
        "formulario_cadastrar_editar_webhook.html", context=contexto.serializar()
    )


@router.put("/webhook/{id_webhook}")
def editar_webhook(
    request: Request,
    id_webhook: str,
    webhook: WebhookParaEscrever = Body(...),
    usuario: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    barramento = bootstrap_inicial_setup(
        usuario=UsuarioComIdEmpresa(
            id=usuario.usuario.id, id_empresa=usuario.usuario.id_empresa
        )
    )

    try:
        headers_formatados = webhook.validar_headers()

        comando = EditarWebhook(
            id=IdDeEntidade(id_webhook),
            nome=Nome(webhook.nome),
            url=Url(webhook.url),
            evento=EventoDeWebhook(webhook.evento),
            ativo=True if webhook.ativo == StatusWebhook.ativado else False,
            headers=Headers(headers_formatados) if headers_formatados else None,
        )

        barramento.tratar(comando)

        resultado = RetornoEscritaWebhook(
            request=request, mensagem="Webhook editado com sucesso", erro=False
        )
    except HTTPException as e:
        resultado = RetornoEscritaWebhook(
            request=request, mensagem=getattr(e, "detail") or str(e), erro=True
        )

    return templates.TemplateResponse(
        "conteudo_resultado.html", context=resultado.serializar()
    )


@router.delete("/webhook/{id_webhook}")
def deletar_webhook(
    request: Request,
    id_webhook: str,
    usuario: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    barramento = bootstrap_inicial_setup(
        usuario=UsuarioComIdEmpresa(
            id=usuario.usuario.id, id_empresa=usuario.usuario.id_empresa
        )
    )

    comando = RemoverWebhook(id=IdDeEntidade(id_webhook))

    try:
        barramento.tratar(comando)

        resultado = RetornoEscritaWebhook(
            request=request, mensagem="Webhook removido com sucesso", erro=False
        )
    except Exception as e:
        resultado = RetornoEscritaWebhook(request=request, mensagem=str(e), erro=True)

    return templates.TemplateResponse(
        "conteudo_resultado_com_redirecionamento.html", context=resultado.serializar()
    )


@router.post("/webhooks")
def cadastrar_webhook(
    request: Request,
    webhook: WebhookParaEscrever = Body(...),
    usuario: Autenticacao = Depends(usuario_autenticado),
) -> _TemplateResponse:
    barramento = bootstrap_inicial_setup(
        usuario=UsuarioComIdEmpresa(
            id=usuario.usuario.id, id_empresa=usuario.usuario.id_empresa
        )
    )

    try:
        headers_formatados = webhook.validar_headers()

        comando = CadastrarWebhook(
            nome=Nome(webhook.nome),
            url=Url(webhook.url),
            evento=EventoDeWebhook(webhook.evento),
            ativo=True if webhook.ativo == StatusWebhook.ativado else False,
            headers=Headers(headers_formatados) if headers_formatados else None,
        )

        barramento.tratar(comando)

        resultado = RetornoEscritaWebhook(
            request=request, mensagem="Webhook cadastrado com sucesso", erro=False
        )
    except Exception as e:
        resultado = RetornoEscritaWebhook(
            request=request, mensagem=getattr(e, "detail") or str(e), erro=True
        )

    return templates.TemplateResponse(
        "conteudo_resultado.html", context=resultado.serializar()
    )

```

_Tokens: 2008_

---

# pontos_de_entrada/schemas/webhook.py

```python
import json
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from typing import Optional, Dict, List
from uuid import UUID

from fastapi import Request, HTTPException
from pydantic import BaseModel, Field, AnyUrl, model_validator
from typing_extensions import Self

from contextos_de_negocio.gerenciamento_de_webhook.dominio.objetos_de_valor.webhook import (
    EventoDeWebhook,
)
from libs.visualizador.filtros import PesquisaResultado, Paginacao, Pesquisa


class CadastroWebhook(BaseModel):
    nome: str = Field(description="Nome do webhook")
    url: AnyUrl = Field(description="URL do endpoint a ser notificado do evento ocorrido")
    ativo: bool = Field(
        default=False, description="Ativa ou não o gerenciamento_de_webhook"
    )
    evento: EventoDeWebhook = Field(
        description="Evento de gerenciamento_de_webhook a ser cadastrado"
    )
    headers: Optional[Dict[str, str]] = Field(
        default=None, description="Headers a serem enviados no webhook"
    )


class EditarWebhookPedido(BaseModel):
    nome: Optional[str] = Field(default=None, description="Nome do webhook")
    url: Optional[AnyUrl] = Field(
        default=None, description="URL do endpoint a ser notificado do evento ocorrido"
    )
    ativo: Optional[bool] = Field(
        default=None, description="Ativa ou não o gerenciamento_de_webhook"
    )
    evento: Optional[EventoDeWebhook] = Field(
        default=None, description="Evento de gerenciamento_de_webhook a ser cadastrado"
    )
    headers: Optional[Dict[str, str]] = Field(
        default=None, description="Headers a serem enviados no webhook"
    )

    @model_validator(mode="after")
    def valida_se_ao_menos_um_campo_esta_preenchido(self) -> Self:
        if not any([self.nome, self.url, self.ativo, self.evento]):
            raise ValueError(
                f"Pelo menos um dos campos {[campo for campo in self.model_fields.keys()]} deve ser preenchido"
            )

        return self


class EditarWebhookResposta(BaseModel):
    id_webhook: str


class WebhookResposta(BaseModel):
    nome: str
    id: str
    id_empresa: str
    url: str
    evento: EventoDeWebhook
    ativo: bool
    headers: Optional[Dict[str, str]]

    criado_em: datetime
    ultima_modificacao_em: datetime
    criado_por: str
    ultima_modificacao_por: str


@dataclass
class ColunaTabela:
    titulo: str


@dataclass
class CabecalhoTabela:
    colunas: list[ColunaTabela]


@dataclass
class ConfiguracaoWebhooks:
    cabecalho: CabecalhoTabela
    filtros: List[str]


class Paginador(BaseModel):
    pagina: int = 0
    por_pagina: int = 10

    def offset(self) -> int:
        return self.pagina * self.por_pagina


class ConsultaWebhooks(BaseModel):
    tipo: Optional[str] = None
    paginador: Paginador = Field(default_factory=Paginador)

    def serializar(self):
        return {"tipo": self.tipo}

    def construir_pesquisa(self) -> Pesquisa:
        return Pesquisa(
            paginacao=Paginacao(
                pagina=self.paginador.pagina, por_pagina=self.paginador.por_pagina
            ),
            ordenacao=[],
            filtros=[],
        )


class EditarWebhookForm(BaseModel):
    id_webhook: UUID

    def serializar(self):
        return {"id_webhook": self.id_webhook}


@dataclass
class ContextoDeRespostaPesquisaWebhooks:
    request: Request
    dados_formulario: dict[str, str]
    resultado: PesquisaResultado[WebhookResposta]
    configuracao: ConfiguracaoWebhooks
    target_do_paginador: str

    def serializar(self):
        return {
            "request": self.request,
            "dados_formulario": self.dados_formulario,
            "resultado": self.resultado,
            "configuracao": self.configuracao,
            "target_do_paginador": self.target_do_paginador,
        }


@dataclass
class ContextoDePaginaInicialWebhooks:
    request: Request
    configuracao: ConfiguracaoWebhooks

    def serializar(self):
        return {
            "request": self.request,
            "configuracao": self.configuracao,
        }


class StatusWebhook(StrEnum):
    ativado: str = "ativado"
    desativado: str = "desativado"


class Webhook(BaseModel):
    nome: str
    evento: str
    url: str
    ativo: bool
    headers: Optional[str]

    @dataclass
    class CabecalhoComFormatoInvalido(HTTPException):
        status_code = 400
        detail = (
            "Os headers informados são inválidos. Utilize o formato { 'chave': 'valor' }"
        )

    def validar_headers(self) -> Dict[str, str]:
        parseado = None
        try:
            if self.headers:
                parseado = json.loads(self.headers)
                if not isinstance(parseado, dict):
                    raise self.CabecalhoComFormatoInvalido
        except (json.JSONDecodeError, TypeError):
            raise self.CabecalhoComFormatoInvalido

        return parseado


class WebhookParaEscrever(Webhook):
    ativo: StatusWebhook


class WebhookComId(Webhook):
    id: UUID


@dataclass
class RetornoEscritaWebhook:
    request: Request
    mensagem: Optional[str]
    erro: bool

    def serializar(self):
        return {"request": self.request, "mensagem": self.mensagem, "erro": self.erro}


@dataclass
class ContextoFormularioWebhook:
    request: Request
    eventos_possiveis: List[str] = field(
        default_factory=lambda: [evento.value for evento in EventoDeWebhook], init=False
    )

    def serializar(self):
        return {"request": self.request, "eventos_possiveis": self.eventos_possiveis}


@dataclass
class ContextoDeEditarWebhook(ContextoFormularioWebhook):
    webhook: Webhook

    def serializar(self):
        return {**super().serializar(), "webhook": self.webhook}


class FiltrosWebhook(StrEnum):
    todos = "todos"

```

_Tokens: 1458_

---

