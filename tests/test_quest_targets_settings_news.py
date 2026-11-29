import unittest

import test_quest_targets as addon


class SettingsNewsTests(unittest.TestCase):
    setUp = addon.QuestTargetsTests.setUp

    def test_badges_follow_visible_rows_and_survive_only_until_seen(self):
        self.lua.execute("""
            local version='1.8.6-preview.1'
            C_AddOns={GetAddOnMetadata=function() return version end}
            QuestTargetsNewsDB={}
            SettingsPanel=CreateFrame('Frame', nil, UIParent)
            local category={}
            local sidebarRow=CreateFrame('Frame', nil, SettingsPanel)
            sidebarRow.Label={GetStringWidth=function() return 24 end}
            local categoryVisible=true
            local categoryList={
                FindCategoryElementData=function(_, key) if key==category then return key end end,
                ScrollBox={FindFrame=function() if categoryVisible then return sidebarRow end end},
            }
            SettingsPanel.GetCategoryList=function() return categoryList end
            local page=CreateFrame('Frame', nil, SettingsPanel)
            local row=CreateFrame('Frame', nil, page)
            local intro, zones, old = {}, {}, {}
            local initializer=intro
            row.GetElementData=function() return initializer end
            page.ScrollBox={ForEachFrame=function(_, callback) callback(row) end}
            page:Hide()

            local keys={[intro]='introSettings',[zones]='groupQuestZones',[old]='language'}
            NS.SettingsNews.Attach(category, {page}, keys)
            local sidebar=frames[#frames]
            local watcher=sidebar.parent
            watcher.scripts.OnUpdate(watcher, .2)
            assert(sidebar:IsShown() and sidebar.point[2]==sidebarRow.Label)
            assert(not QuestTargetsNewsDB.settingsSeen.introSettings)
            categoryVisible=false
            watcher.scripts.OnUpdate(watcher, .2)
            assert(not sidebar:IsShown())
            categoryVisible=true

            page:Show()
            watcher.scripts.OnUpdate(watcher, .2)
            local badge=frames[#frames]
            assert(badge.parent==row and badge.template=='NewFeatureLabelTemplate' and badge:IsShown())
            assert(QuestTargetsNewsDB.settingsSeen.introSettings)
            initializer=old
            watcher.scripts.OnUpdate(watcher, .2)
            assert(not badge:IsShown() and not QuestTargetsNewsDB.settingsSeen.language)
            initializer=zones
            watcher.scripts.OnUpdate(watcher, .2)
            assert(badge:IsShown() and QuestTargetsNewsDB.settingsSeen.groupQuestZones)
            watcher.scripts.OnHide(watcher)
            assert(not sidebar:IsShown() and not badge:IsShown() and not watcher.scripts.OnUpdate)
            local count=#frames
            version='1.8.6-preview.2'
            NS.SettingsNews.Attach(category, {page}, keys)
            assert(#frames==count, 'Another preview of the same release must not reset badges')
        """)
