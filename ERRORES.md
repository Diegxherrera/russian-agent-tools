# Banco de errores

Errores recurrentes de Diego, acumulados entre sesiones. Es la memoria de fallos del sistema: el historial guarda lo de cada día, este archivo guarda lo que se repite.

**Quién lo toca:** `corregir-ficha` (suma ocurrencias y fecha), `registrar-sesion` y `registrar-clase` (errores de clase), `crear-ficha` (saca de aquí ≥ 20 % de cada ficha) y `ruso` (lee los activos al empezar).

**Estados:** `activo` (salió en los últimos 14 días) · `vigilando` (no sale desde hace 14 días; repasar de vez en cuando) · `superado` (3 sesiones seguidas sin aparecer donde podía aparecer).
**Reglas:** un error nuevo entra con `veces: 1`. Si un error `superado` vuelve, pasa a `activo` y se anota la recaída. Nunca se borran filas.

## Trampas fijas

Diego pidió (2026-12-17) que estas entren **en toda práctica que pueda incluirlas**, aunque su estado no sea `activo` y aunque el tema de la ficha sea otro. Solo salen de aquí cuando él lo diga.

| ID | Qué meter | Ejemplos para rotar |
|---|---|---|
| E39 | Expresión de tiempo en acusativo sin preposición, sobre todo con femeninos | ка́ждую неде́лю · ка́ждую суббо́ту · всю ночь · одну́ мину́ту; contraste: на э́той неде́ле (preposicional) |
| E40 | Objeto directo masculino: inanimado sin cambio, animado en -а / -я | Я ви́жу парк / бра́та · Я люблю́ го́род / дру́га · Я зна́ю э́тот музе́й / э́того учи́теля |

| ID | Error | Mal → Bien | Tipo | Objetivo | Veces | Primera | Última | Estado |
|---|---|---|---|---|---|---|---|---|
| E01 | Falta la coma antes de чем, что, потому что, но, а, зато, пожалуйста | жарче чем там → жа́рче**,** чем там | ortografía | A1-GRA-26 | 24+ | 2026-09 | 2026-12-29 | activo |
| E02 | Ahora vs. habitual en verbos de movimiento | Ты идёшь в библиотеку редко → Ты ре́дко **хо́дишь** в библиоте́ку | movimiento | A1-GRA-24 | 5 | 2026-12-15 | 2026-12-17 | activo |
| E03 | Posesivo en acusativo tras с (con) | с моего брата → с **мои́м бра́том** | caso | A1-GRA-11 | 5 | 2026-10-30 | 2026-11-06 | vigilando |
| E04 | Edad con sujeto en nominativo + pronombre | Мой папа ему 50 лет → **Моему́ па́пе** 50 лет | caso | A1-GRA-10 | 6 | 2026-11-08 | 2026-12-17 | activo |
| E05 | Dativo de pronombre confundido con genitivo | Их 5 лет / У ним есть машина → **Им** 5 лет / **У них** есть маши́на | caso | A1-GRA-12 | 3 | 2026-11-19 | 2026-11-19 | vigilando |
| E06 | год / года / лет | Мне 21 лет → Мне два́дцать оди́н **год** | concordancia | A1-GRA-09 | 4 | 2026-11-19 | 2026-12-17 | activo |
| E07 | 2-4 + plural en lugar de genitivo singular | три братья / две коты → три **бра́та** / два **кота́** | concordancia | A1-GRA-09 | 4 | 2026-11-19 | 2026-12-17 | activo |
| E08 | нет con nominativo/instrumental, o junto a есть | нет сестрой / нет есть сестра → нет **сестры́** | caso | A1-GRA-08 | 3 | 2026-11-02 | 2026-11-10 | vigilando |
| E09 | Sujeto en acusativo (no hay verbo que actúe) | Моего брат очень умный → **Мой брат** о́чень у́мный | caso | A1-GRA-07 | 3 | 2026-11-02 | 2026-11-08 | vigilando |
| E10 | Masculino animado en acusativo con -у | Я вижу моего брату → Я ви́жу моего́ **бра́та** | caso | A1-GRA-07 | 3 | 2026-10-27 | 2026-11-02 | vigilando |
| E11 | папа / дядя: posesivo femenino o caso equivocado | с моей дядю → с **мои́м дя́дей** | caso | A1-GRA-13 | 3 | 2026-11-02 | 2026-11-08 | vigilando |
| E12 | в / на con lugares fijos | на университете · в концерт · на комнате → в университе́те · на конце́рт · в ко́мнате | rección | A1-GRA-06 | 6 | 2026-09 | 2026-11-06 | vigilando |
| E13 | «Estoy» sin el -е del preposicional en sustantivos en consonante | Я на урок → Я на уро́ке | caso | A1-GRA-05 | 11 | 2026-09 | 2026-12-29 | activo |
| E14 | Días: во / в y acusativo de los femeninos | в вторник · во понедельник · в пятница → во вто́рник · в понеде́льник · в пя́тницу | caso | A1-GRA-28 | 4 | 2026-10-27 | 2026-10-27 | vigilando |
| E15 | Idiomas con -ий en lugar de -и | по-русский → по-ру́сски | ortografía | A1-LEX-01 | 3 | 2026-11-02 | 2026-11-10 | vigilando |
| E16 | старый / маленький para hermanos | моя старая сестра · мой маленький брат → моя́ **ста́ршая** сестра́ · мой **мла́дший** брат | léxico | A1-LEX-01 | 2 | 2026-11-22 | 2026-12-03 | activo |
| E17 | его / её en lugar de свой cuando el dueño es el sujeto | живёт в городе с её мамой → живёт в го́роде **со свое́й** ма́мой | caso | A2-GRA-08 | 11 | 2026-09 | 2026-12-29 | activo |
| E18 | El adjetivo no concuerda con un sustantivo femenino | Моя мама щедрый → Моя́ ма́ма **ще́драя** | concordancia | A1-GRA-15 | 2 | 2026-11-26 | 2026-11-26 | vigilando |
| E19 | время / час, y genitivo de время | нет время → нет **вре́мени** · «hora» = **час** | léxico | A1-LEX-08 | 4 | 2026-11-26 | 2026-12-29 | activo |
| E20 | Parte del día para las 23:00 | одиннадцать часов ночи → одиннадцать часо́в **ве́чера** | léxico | A1-GRA-27 | 3 | 2026-10 | 2026-12-17 | activo |
| E21 | Horas: в половине, без четверти + número normal, nunca в + сейчас | в половина восьмого · в без четверти восемь → в полови́не восьмо́го · без че́тверти во́семь | caso | A1-GRA-27 | 12 | 2026-10 | 2026-12-29 | activo |
| E22 | Plurales irregulares en -ья y учителя | сынья · учетля · кроватя → сыновья́ · учителя́ · крова́ти | ortografía | A1-GRA-03 | 7 | 2026-10 | 2026-12-01 | vigilando |
| E23 | Verbo sin conjugar o mal conjugado | Я любить · Я виду · он работаешь → Я люблю́ · Я ви́жу · он рабо́тает | conjugacion | A1-GRA-18 | 8 | 2026-10-30 | 2026-12-18 | activo |
| E24 | Instrumental de profesión que se declina como adjetivo | полицейском · пожарном → полице́йским · пожа́рным | caso | A1-GRA-11 | 3 | 2026-11-22 | 2026-12-16 | activo |
| E25 | Pares de vocabulario que se cruzan | рот ↔ губы · официант ↔ продавец · длинные ↔ короткие | léxico | A1-LEX-01 | 5 | 2026-10-26 | 2026-11-26 | vigilando |
| E26 | «Todos los lunes» con все | все понедельники → ка́ждый понеде́льник / по понеде́льникам | léxico | A2-GRA-32 | 1 | 2026-12-15 | 2026-12-15 | activo |
| E27 | Estación de tren y aspecto tras надо | где станция… садиться на поезд → где вокза́л… сесть на по́езд | léxico | A1-LEX-07 | 1 | 2026-12-15 | 2026-12-15 | activo |
| E28 | Nominativo tras между | между Украина и Россия → ме́жду **Украи́ной** и **Росси́ей** | caso | A1-GRA-11 | 1 | 2026-12-16 | 2026-12-16 | activo |
| E29 | о («sobre») por или («o») | о нет? → **и́ли** нет? | léxico | — | 1 | 2026-12-16 | 2026-12-16 | activo |
| E30 | Genitivo plural en lugar de nominativo singular | это слов → э́то **сло́во** | caso | — | 1 | 2026-12-16 | 2026-12-16 | activo |
| E31 | э́то de unión («X — э́то Y») leído como «este/estos» | Росси́я и Украи́на — э́то две страны́: «son estos dos países» → «**son** dos países» | léxico | — | 1 | 2026-12-16 | 2026-12-16 | activo |
| E32 | говори́т + cita («dice») confundido con говори́т о («habla de») | Росси́я говори́т: «…»: «habla de» → «**dice**» | rección | — | 2 | 2026-12-16 | 2026-12-16 | activo |
| E33 | на́до con acusativo y verbo conjugado | Меня надо знаю → **Мне** на́до **знать** | caso | A1-GRA-10 | 1 | 2026-12-15 | 2026-12-15 | activo |
| E34 | для + infinitivo en lugar de что́бы | У меня час для estudiar → У меня́ есть час**, что́бы учи́ть** ру́сский | rección | — | 1 | 2026-12-16 | 2026-12-16 | activo |
| E35 | Escribir а por la о átona | Мая мама → **Моя́** ма́ма | ortografía | A0-FON-12 | 1 | 2026-09 | 2026-09 | vigilando |
| E36 | Nombres propios mal transcritos | мариа · Жуан · Алехандро → Мари́**я** · **Х**уа́н · Алекса́ндр | ortografía | A0-LEX-03 | 5 | 2026-09 | 2026-12-29 | activo |
| E37 | и en lugar de а al contrastar o cambiar de persona | бабушка старая и мама молодая → ба́бушка ста́рая**, а** ма́ма молода́я | léxico | A1-GRA-26 | 4 | 2026-09 | 2026-09 | vigilando |
| E38 | Preposicional de los femeninos en -я | на этой недели → на э́той неде́л**е** | caso | A1-GRA-05 | 1 | 2026-09 | 2026-09 | vigilando |
| E39 | Acusativo de tiempo (frecuencia o duración sin preposición) con los femeninos | каждая неделя → ка́жд**ую** неде́л**ю** · вся ночь → вс**ю** ночь | caso | A1-GRA-07 | 2 | 2026-12-17 | 2026-12-17 | activo |
| E40 | Acusativo masculino: cosa = igual que el nominativo; persona o animal = -а / -я (no lo recuerda) | Я вижу парка · Я вижу брат → Я ви́жу парк · Я ви́жу бра́т**а** | caso | A1-GRA-07 | 3 | 2026-12-17 | 2026-12-17 | activo |
| E41 | Movimiento hacia un lugar con el preposicional (-е) | хожу в спортзале · ходим в больнице · ходит в университете → хожу́ в спортза́л · хо́дим в больни́цу · хо́дит в университе́т | caso | A1-GRA-07 | 7 | 2026-11-02 | 2026-12-29 | activo |
| E42 | «A casa de alguien» sin к + dativo | хожу в моим другом дома → хожу́ к моему́ дру́гу / к нему́ | rección | A1-GRA-10 | 2 | 2026-12-16 | 2026-12-17 | activo |
| E43 | Medio de transporte sin на + preposicional | в машины → на маши́не · на автобус → на авто́бусе | rección | A1-LEX-07 | 1 | 2026-12-17 | 2026-12-17 | activo |
| E44 | под / над / за / перед (dónde está) sin instrumental | под глаз → под гла́зом | caso | A1-GRA-11 | 1 | 2026-12-17 | 2026-12-17 | activo |
| E45 | Acusativo femenino quitando la -а en vez de cambiarla a -у | в библиотек · в школ → в библиоте́ку · в шко́лу | caso | A1-GRA-07 | 2 | 2026-12-17 | 2026-12-17 | activo |
| E46 | после sin sustantivo para «más tarde / después» | После, я… → По́зже я… · Пото́м я… | léxico | — | 2 | 2026-12-17 | 2026-12-17 | activo |
| E47 | э́тот / э́та / э́то no concuerda con el género ruso (se guía por el español o el oído) | э́то го́род · э́тот метро́ · э́та кафе́ → э́тот го́род · э́то метро́ · э́то кафе́ | concordancia | A1-GRA-14 | 3 | 2026-12-17 | 2026-12-17 | activo |
| E48 | Dativo de edad con el pronombre duplicado (calco de «a mi madre le…») | Мое́й ма́ме ей 44 го́да → Мое́й ма́ме 44 го́да | caso | A1-GRA-10 | 6 | 2026-12-17 | 2026-12-17 | activo |
| E49 | Acusativo y preposicional del posesivo + sustantivo mezclados con dativo e instrumental | вижу мою маме · о моём братом · о моим брата → ви́жу мою́ ма́му · о моём бра́те | caso | A1-GRA-13 | 7 | 2026-12-17 | 2026-12-18 | activo |
| E50 | -ться (infinitivo) en lugar de -тся (3.ª persona) | он садиться · он ложиться → он сади́тся · он ложи́тся | ortografía | A1-GRA-20 | 2 | 2026-12-17 | 2026-12-17 | activo |
| E51 | встаю escrito «встяю» | я встяю → я встаю́ | ortografía | A1-GRA-20 | 2 | 2026-11-28 | 2026-12-17 | activo |
| E52 | «Ni… ni» en negación con или | не было аптеки или банка → не́ было ни апте́ки, ни ба́нка | léxico | A1-GRA-08 | 1 | 2026-12-29 | 2026-12-29 | activo |
| E53 | сразу («enseguida») por вдруг («de repente») | но сразу пошла домой → но вдруг пошла́ домо́й | léxico | — | 1 | 2026-12-29 | 2026-12-29 | activo |
| E54 | Estilo indirecto con el tiempo cambiado como en español | Я думал, что он любил её → Я ду́мал, что он её лю́бит | aspecto | A2-GRA-27 | 1 | 2026-12-29 | 2026-12-29 | activo |
| E55 | «No está (allí)» con он / она не там en vez de нет + genitivo | она не там → её там нет | caso | A1-GRA-08 | 1 | 2026-12-29 | 2026-12-29 | activo |
| E43 | нет como «¿no?» al final de la frase | Я у Сонии нет? · У нас война до 2027 нет? → …**, да?** / **, пра́вда?** | léxico | — | 2 | 2026-12-16 | 2026-12-17 | activo |

## Recaídas

Anota aquí cuando un error `superado` vuelve a salir: `AAAA-MM-DD · E21 · ejemplo`.
